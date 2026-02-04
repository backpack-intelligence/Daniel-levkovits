"""
Crowdfunding platforms scraper (Kickstarter, Indiegogo)
"""
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
from typing import List, Dict
import logging
import time

logger = logging.getLogger(__name__)

class CrowdfundingScraper:
    """Scrapes crowdfunding platforms for new campaigns"""

    def __init__(self, config):
        self.config = config
        self.keywords = config.get('keywords.primary', [])
        self.days_back = config.get('filtering.days_back', 7)
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }

    def scrape_kickstarter(self) -> List[Dict]:
        """
        Scrape Kickstarter for backpack-related campaigns
        """
        findings = []

        try:
            # Kickstarter discover API
            search_terms = ['backpack', 'travel bag', 'hiking pack', 'modular bag']

            for term in search_terms:
                url = f"https://www.kickstarter.com/discover/advanced?term={term.replace(' ', '+')}&category_id=16&sort=magic&seed=2848542&page=1"

                try:
                    response = requests.get(url, headers=self.headers, timeout=10)
                    soup = BeautifulSoup(response.content, 'html.parser')

                    # Find project cards
                    projects = soup.find_all('div', {'class': 'mb3'}, limit=5)

                    for project in projects:
                        try:
                            title_elem = project.find('a', {'class': 'soft-black'})
                            if not title_elem:
                                continue

                            title = title_elem.text.strip()
                            link = 'https://www.kickstarter.com' + title_elem['href']

                            # Get project details
                            desc_elem = project.find('p', {'class': 'type-12'})
                            description = desc_elem.text.strip() if desc_elem else ''

                            finding = {
                                'title': title,
                                'link': link,
                                'summary': description[:500],
                                'source': 'Kickstarter',
                                'category': 'Funding/Investment',
                                'relevance': self._calculate_relevance(title + ' ' + description),
                                'date': datetime.now()
                            }

                            findings.append(finding)
                            logger.info(f"Found Kickstarter: {title[:50]}...")

                        except Exception as e:
                            logger.debug(f"Error parsing project: {e}")

                    time.sleep(1)  # Rate limiting

                except Exception as e:
                    logger.error(f"Error searching Kickstarter for '{term}': {e}")

        except Exception as e:
            logger.error(f"Kickstarter scraping error: {e}")

        return findings

    def scrape_indiegogo(self) -> List[Dict]:
        """
        Scrape Indiegogo for backpack-related campaigns
        """
        findings = []

        try:
            search_terms = ['backpack', 'travel bag', 'hiking']

            for term in search_terms:
                url = f"https://www.indiegogo.com/explore/all?project_type=campaign&project_timing=all&sort=trending&q={term.replace(' ', '+')}"

                try:
                    response = requests.get(url, headers=self.headers, timeout=10)
                    soup = BeautifulSoup(response.content, 'html.parser')

                    # Find project cards (structure may vary)
                    projects = soup.find_all('div', {'class': 'discoverableCard'}, limit=5)

                    for project in projects:
                        try:
                            title_elem = project.find('a')
                            if not title_elem:
                                continue

                            title = title_elem.get('title', '').strip()
                            link = 'https://www.indiegogo.com' + title_elem['href'] if title_elem['href'].startswith('/') else title_elem['href']

                            finding = {
                                'title': title,
                                'link': link,
                                'summary': f"Indiegogo campaign: {title}",
                                'source': 'Indiegogo',
                                'category': 'Funding/Investment',
                                'relevance': self._calculate_relevance(title),
                                'date': datetime.now()
                            }

                            findings.append(finding)
                            logger.info(f"Found Indiegogo: {title[:50]}...")

                        except Exception as e:
                            logger.debug(f"Error parsing project: {e}")

                    time.sleep(1)  # Rate limiting

                except Exception as e:
                    logger.error(f"Error searching Indiegogo for '{term}': {e}")

        except Exception as e:
            logger.error(f"Indiegogo scraping error: {e}")

        return findings

    def _calculate_relevance(self, text: str) -> str:
        """Calculate relevance based on keywords"""
        text_lower = text.lower()

        high_priority = ['modular', 'innovation', 'revolutionary', 'patent', 'system']
        medium_priority = ['backpack', 'organization', 'travel', 'hiking']

        high_count = sum(1 for kw in high_priority if kw in text_lower)
        medium_count = sum(1 for kw in medium_priority if kw in text_lower)

        if high_count >= 2:
            return 'High'
        elif high_count >= 1 or medium_count >= 2:
            return 'Medium'
        else:
            return 'Low'

    def scrape(self) -> List[Dict]:
        """
        Run all crowdfunding scrapers
        """
        logger.info("🔍 Searching crowdfunding platforms...")
        findings = []

        findings.extend(self.scrape_kickstarter())
        findings.extend(self.scrape_indiegogo())

        logger.info(f"Found {len(findings)} crowdfunding campaigns")
        return findings
