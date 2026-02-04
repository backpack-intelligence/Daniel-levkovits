"""
Reddit scraper for user feedback and discussions
"""
import praw
from datetime import datetime, timedelta
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

class RedditScraper:
    """Scrapes Reddit for user feedback and discussions"""

    def __init__(self, config):
        self.config = config
        self.subreddits = config.get('reddit.subreddits', [])
        self.search_terms = config.get('reddit.search_terms', [])
        self.days_back = config.get('filtering.days_back', 7)

        # Initialize Reddit client
        self.reddit = None
        try:
            if config.reddit_client_id and config.reddit_client_secret:
                self.reddit = praw.Reddit(
                    client_id=config.reddit_client_id,
                    client_secret=config.reddit_client_secret,
                    user_agent=config.reddit_user_agent
                )
                logger.info("✓ Reddit API connected")
        except Exception as e:
            logger.warning(f"Reddit API not configured: {e}")

    def scrape(self) -> List[Dict]:
        """
        Scrape Reddit for relevant discussions
        """
        if not self.reddit:
            logger.warning("Reddit scraper skipped - API not configured")
            return []

        logger.info("🔍 Searching Reddit...")
        findings = []
        cutoff_time = datetime.now().timestamp() - (self.days_back * 86400)

        try:
            for subreddit_name in self.subreddits:
                subreddit = self.reddit.subreddit(subreddit_name)

                for search_term in self.search_terms:
                    try:
                        # Search in the subreddit
                        for post in subreddit.search(search_term, time_filter='week', limit=10):

                            # Filter by date
                            if post.created_utc < cutoff_time:
                                continue

                            # Check relevance
                            relevance = self._calculate_relevance(post.title + ' ' + post.selftext)

                            if relevance == 'Low':
                                continue

                            finding = {
                                'title': post.title,
                                'link': f"https://reddit.com{post.permalink}",
                                'summary': self._get_summary(post),
                                'source': 'Reddit',
                                'category': 'User Feedback',
                                'relevance': relevance,
                                'date': datetime.fromtimestamp(post.created_utc)
                            }

                            findings.append(finding)
                            logger.info(f"Found Reddit post: {post.title[:50]}...")

                    except Exception as e:
                        logger.error(f"Error searching r/{subreddit_name} for '{search_term}': {e}")

        except Exception as e:
            logger.error(f"Reddit scraping error: {e}")

        logger.info(f"Found {len(findings)} Reddit discussions")
        return findings

    def _get_summary(self, post) -> str:
        """Extract summary from post"""
        text = post.selftext[:300] if post.selftext else ''

        # Add top comment if exists
        try:
            post.comments.replace_more(limit=0)
            if post.comments:
                top_comment = post.comments[0].body[:200]
                text += f"\n\nTop comment: {top_comment}"
        except:
            pass

        return text

    def _calculate_relevance(self, text: str) -> str:
        """Calculate relevance based on keywords"""
        text_lower = text.lower()

        # Negative keywords
        exclude = self.config.get('filtering.exclude_keywords', [])
        if any(kw in text_lower for kw in exclude):
            return 'Low'

        # High priority indicators
        high_priority = ['frustrated', 'problem', 'issue', 'modular', 'organization', 'wish', 'innovation']
        medium_priority = ['backpack', 'pack', 'organize', 'access', 'compartment']

        high_count = sum(1 for kw in high_priority if kw in text_lower)
        medium_count = sum(1 for kw in medium_priority if kw in text_lower)

        if high_count >= 2:
            return 'High'
        elif high_count >= 1 or medium_count >= 2:
            return 'Medium'
        else:
            return 'Low'
