"""
Quick setup validation script
Checks if all required configurations are set correctly
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Colors for terminal
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def check(name, condition, fix_instruction=""):
    """Print check result"""
    if condition:
        print(f"{GREEN}✓{RESET} {name}")
        return True
    else:
        print(f"{RED}✗{RESET} {name}")
        if fix_instruction:
            print(f"  {YELLOW}→{RESET} {fix_instruction}")
        return False

def main():
    print(f"\n{BLUE}{'=' * 60}{RESET}")
    print(f"{BLUE}🎒 Backpack Intelligence - Setup Validation{RESET}")
    print(f"{BLUE}{'=' * 60}{RESET}\n")

    all_good = True

    # Check Python version
    import sys
    python_version = sys.version_info
    all_good &= check(
        "Python 3.9+",
        python_version >= (3, 9),
        "Update Python from https://www.python.org/downloads/"
    )

    # Check .env file
    env_exists = Path(".env").exists()
    all_good &= check(
        ".env file exists",
        env_exists,
        "Run: cp .env.example .env"
    )

    if env_exists:
        load_dotenv()

        # Check Notion config
        notion_key = os.getenv('NOTION_API_KEY')
        all_good &= check(
            "NOTION_API_KEY is set",
            notion_key and len(notion_key) > 10,
            "Add your Notion API key to .env file"
        )

        notion_db = os.getenv('NOTION_DATABASE_ID')
        all_good &= check(
            "NOTION_DATABASE_ID is set",
            notion_db and len(notion_db) > 10,
            "Add your Notion Database ID to .env file"
        )

        # Check optional configs
        reddit_id = os.getenv('REDDIT_CLIENT_ID')
        check(
            "Reddit API configured (optional)",
            reddit_id and len(reddit_id) > 5,
            "Add Reddit credentials for Reddit scraping (see SETUP.md)"
        )

    # Check dependencies
    try:
        import requests
        check("requests installed", True)
    except ImportError:
        all_good &= check("requests installed", False, "Run: pip install -r requirements.txt")

    try:
        import notion_client
        check("notion-client installed", True)
    except ImportError:
        all_good &= check("notion-client installed", False, "Run: pip install -r requirements.txt")

    try:
        import yaml
        check("PyYAML installed", True)
    except ImportError:
        all_good &= check("PyYAML installed", False, "Run: pip install -r requirements.txt")

    # Check config.yaml
    config_exists = Path("config.yaml").exists()
    all_good &= check(
        "config.yaml exists",
        config_exists,
        "config.yaml file is missing"
    )

    # Summary
    print(f"\n{BLUE}{'=' * 60}{RESET}")
    if all_good:
        print(f"{GREEN}✓ All required checks passed!{RESET}")
        print(f"\n{GREEN}You're ready to run:{RESET}")
        print(f"  {BLUE}python src/main.py{RESET}")
    else:
        print(f"{RED}✗ Some checks failed{RESET}")
        print(f"\n{YELLOW}Please fix the issues above and try again.{RESET}")
        print(f"{YELLOW}See SETUP.md for detailed instructions.{RESET}")

    print(f"{BLUE}{'=' * 60}{RESET}\n")

    return 0 if all_good else 1

if __name__ == "__main__":
    import sys
    sys.exit(main())
