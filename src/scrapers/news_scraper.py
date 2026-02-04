"""
News scraper for backpack industry news
"""
import requests
import feedparser
from datetime import datetime, timedelta
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

class NewsScraper:
    """Scrapes news from RSS feeds and news sites"""

    def __init__(self, config):
        self.config = config
        self.keywords = config.get('keywords.primary', [])
        self.sources = config.get('news_sources', [])
        self.days_back = config.get('filtering.days_back', 7)

    def search_google_news(self) -> List[Dict]:
        """
        Search Google News RSS for relevant articles
        """
        findings = []

        for keyword in self.keywords:
            try:
                # Google News RSS feed
                url = f"https://news.google.com/rss/search?q={keyword.replace(' ', '+')}&hl=en-US&gl=US&ceid=US:en"

                feed = feedparser.parse(url)

                for entry in feed.entries[:5]:  # Top 5 per keyword
                    # Parse publication date
                    pub_date = datetime(*entry.published_parsed[:6]) if hasattr(entry, 'published_parsed') else datetime.now()

                    # Filter by date
                    if datetime.now() - pub_date > timedelta(days=self.days_back):
                        continue

                    finding = {
                        'title': entry.title,
                        'link': entry.link,
                        'summary': entry.get('summary', '')[:500],
                        'source': 'Google News',
                        'category': 'Industry News',
                        'relevance': self._calculate_relevance(entry.title + ' ' + entry.get('summary', '')),
                        'date': pub_date
                    }

                    findings.append(finding)
                    logger.info(f"Found news: {entry.title[:50]}...")

            except Exception as e:
                logger.error(f"Error searching Google News for '{keyword}': {e}")

        return findings

    def _calculate_relevance(self, text: str) -> str:
        """
        Calculate relevance score based on keywords
        """
        text_lower = text.lower()

        # High priority keywords
        high_priority = ['modular', 'innovation', 'new product', 'revolutionary', 'patent']
        medium_priority = ['backpack', 'hiking', 'trekking', 'travel']

        high_count = sum(1 for kw in high_priority if kw in text_lower)
        medium_count = sum(1 for kw in medium_priority if kw in text_lower)

        if high_count >= 2:
            return 'High'
        elif high_count >= 1 or medium_count >= 3:
            return 'Medium'
        else:
            return 'Low'

    def scrape(self) -> List[Dict]:
        """
        Run all news scrapers
        """
        logger.info("🔍 Searching for news...")
        findings = []

        # Google News
        findings.extend(self.search_google_news())

        logger.info(f"Found {len(findings)} news articles")
        return findings
