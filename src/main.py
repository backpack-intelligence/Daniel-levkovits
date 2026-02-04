"""
Main entry point for the Backpack Intelligence System
"""
import logging
import sys
from datetime import datetime
from typing import List, Dict

from config import config
from notion_client import NotionDB
from scrapers.news_scraper import NewsScraper
from scrapers.reddit_scraper import RedditScraper
from scrapers.crowdfunding_scraper import CrowdfundingScraper
from scrapers.competitor_scraper import CompetitorScraper
from scrapers.patent_scraper import PatentScraper

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('intelligence.log')
    ]
)

logger = logging.getLogger(__name__)

def main():
    """
    Main execution function
    """
    logger.info("=" * 60)
    logger.info("🎒 Backpack Intelligence System Starting")
    logger.info("=" * 60)

    try:
        # Validate configuration
        config.validate()
        logger.info("✓ Configuration validated")

    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        logger.error("\nPlease set up your .env file with required API keys.")
        logger.error("See .env.example for reference.")
        return 1

    # Initialize Notion client
    try:
        notion = NotionDB(
            api_key=config.notion_api_key,
            database_id=config.notion_database_id
        )
        logger.info("✓ Notion client initialized")
    except Exception as e:
        logger.error(f"Failed to initialize Notion client: {e}")
        return 1

    # Initialize scrapers
    scrapers = [
        ("News", NewsScraper(config)),
        ("Reddit", RedditScraper(config)),
        ("Crowdfunding", CrowdfundingScraper(config)),
        ("Competitors", CompetitorScraper(config)),
        ("Patents", PatentScraper(config))
    ]

    # Collect all findings
    all_findings = []
    stats = {
        'total': 0,
        'by_source': {},
        'by_relevance': {'High': 0, 'Medium': 0, 'Low': 0}
    }

    # Run each scraper
    for name, scraper in scrapers:
        try:
            logger.info(f"\n{'=' * 60}")
            logger.info(f"Running {name} Scraper")
            logger.info(f"{'=' * 60}")

            findings = scraper.scrape()

            # Filter and deduplicate
            filtered_findings = []
            for finding in findings:
                # Skip low relevance if configured
                min_relevance = config.get('filtering.min_relevance_score', 0)
                if finding.get('relevance') == 'Low' and min_relevance > 0.3:
                    continue

                # Check for duplicates
                if notion.check_duplicate(finding.get('link', '')):
                    logger.debug(f"Skipping duplicate: {finding.get('title', 'Unknown')}")
                    continue

                filtered_findings.append(finding)

            all_findings.extend(filtered_findings)

            # Update stats
            stats['by_source'][name] = len(filtered_findings)
            for finding in filtered_findings:
                stats['by_relevance'][finding.get('relevance', 'Medium')] += 1

            logger.info(f"✓ {name}: Found {len(filtered_findings)} new findings")

        except Exception as e:
            logger.error(f"✗ {name} scraper failed: {e}")
            continue

    # Update Notion
    logger.info(f"\n{'=' * 60}")
    logger.info("Updating Notion Database")
    logger.info(f"{'=' * 60}")

    if all_findings:
        success_count = notion.add_findings(all_findings)
        stats['total'] = len(all_findings)
        stats['uploaded'] = success_count

        logger.info(f"\n✓ Successfully added {success_count}/{len(all_findings)} findings to Notion")
    else:
        logger.info("\nℹ No new findings to add")

    # Print summary
    print_summary(stats)

    logger.info("\n" + "=" * 60)
    logger.info("🎒 Backpack Intelligence System Complete")
    logger.info("=" * 60)

    return 0

def print_summary(stats: Dict):
    """
    Print execution summary
    """
    print("\n" + "=" * 60)
    print("📊 EXECUTION SUMMARY")
    print("=" * 60)

    print(f"\nTotal Findings: {stats['total']}")
    print(f"Uploaded to Notion: {stats.get('uploaded', 0)}")

    print("\nBy Source:")
    for source, count in stats['by_source'].items():
        print(f"  • {source}: {count}")

    print("\nBy Relevance:")
    for level, count in stats['by_relevance'].items():
        emoji = "🔴" if level == "High" else "🟡" if level == "Medium" else "⚪"
        print(f"  {emoji} {level}: {count}")

    print("\n" + "=" * 60)

if __name__ == "__main__":
    sys.exit(main())
