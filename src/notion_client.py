"""
Notion API client for updating the research database
"""
from notion_client import Client
from datetime import datetime
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)

class NotionDB:
    """Notion database manager"""

    def __init__(self, api_key: str, database_id: str):
        self.client = Client(auth=api_key)
        self.database_id = database_id

    def add_finding(self, finding: Dict) -> bool:
        """
        Add a new finding to the Notion database

        Args:
            finding: Dictionary with keys:
                - title: str
                - source: str
                - category: str
                - link: str
                - summary: str
                - relevance: str (High/Medium/Low)

        Returns:
            bool: True if successful
        """
        try:
            properties = {
                "Title": {
                    "title": [
                        {
                            "text": {
                                "content": finding.get('title', 'Untitled')
                            }
                        }
                    ]
                },
                "Source": {
                    "select": {
                        "name": finding.get('source', 'Unknown')
                    }
                },
                "Category": {
                    "select": {
                        "name": finding.get('category', 'Uncategorized')
                    }
                },
                "Link": {
                    "url": finding.get('link', '')
                },
                "Summary": {
                    "rich_text": [
                        {
                            "text": {
                                "content": finding.get('summary', '')[:2000]  # Notion limit
                            }
                        }
                    ]
                },
                "Relevance": {
                    "select": {
                        "name": finding.get('relevance', 'Medium')
                    }
                },
                "Date": {
                    "date": {
                        "start": datetime.now().isoformat()
                    }
                }
            }

            self.client.pages.create(
                parent={"database_id": self.database_id},
                properties=properties
            )

            logger.info(f"✓ Added to Notion: {finding.get('title', 'Untitled')}")
            return True

        except Exception as e:
            logger.error(f"✗ Failed to add to Notion: {e}")
            return False

    def add_findings(self, findings: List[Dict]) -> int:
        """
        Add multiple findings to Notion

        Returns:
            int: Number of successfully added findings
        """
        success_count = 0

        for finding in findings:
            if self.add_finding(finding):
                success_count += 1

        return success_count

    def check_duplicate(self, link: str) -> bool:
        """
        Check if a finding with this link already exists

        Returns:
            bool: True if duplicate exists
        """
        try:
            results = self.client.databases.query(
                database_id=self.database_id,
                filter={
                    "property": "Link",
                    "url": {
                        "equals": link
                    }
                }
            )

            return len(results.get('results', [])) > 0

        except Exception as e:
            logger.warning(f"Error checking duplicate: {e}")
            return False
