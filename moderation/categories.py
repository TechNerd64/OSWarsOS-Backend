
from pathlib import Path

MODERATION_DIR = Path(__file__).parent

BLOCKLIST_FILE = MODERATION_DIR / "blocklist.txt"
ALLOWLIST_FILE = MODERATION_DIR / "allowlist.txt"


def load_categories(filepath):
    """Load and normalize categories from a text file."""

    with open(filepath, "r", encoding="utf-8") as file:
        return [
            line.strip().lower().replace("_", " ")
            for line in file
            if line.strip() and not line.strip().startswith("#")
        ]


BLOCKLIST = load_categories(BLOCKLIST_FILE)
ALLOWLIST = load_categories(ALLOWLIST_FILE)

def category_check(page):
    ## Check if page category is allowed or blocked
    categories = [
        str(category.title)
        .lower()
        .replace("category:", "")
        .replace("_", " ")
        .strip()
        for category in page.categories.values()
    ]

    # blocklist check
    for category in categories:
        for blocked in BLOCKLIST:
            if blocked in category:
                return False

    # allowlist check
    for category in categories:
        for allowed in ALLOWLIST:
            if allowed in category:
                return True

    # DENY is not found in allowlist, and ALLOW is not found in blocklist, so return False
    return False

