# Wikipedia API


# Wikipedia Integration
import wikipediaapi
wiki = wikipediaapi.Wikipedia(
    user_agent="EvolvusOS-26 (evolvusos@gmail.com)",
    language = "en"
)

# Scratch Wiki Integration
import requests
url = "https://en.scratch-wiki.info/w/api.php"


# TextRank
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer
import nltk

try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")

try:
    nltk.data.find("tokenizers/punkt_tab")
except LookupError:
    nltk.download("punkt_tab")

# Allowlist Moderation
from moderation.categories import category_check

def get_swiki(topic, sentences=3):
    params = {
        "action": "query",
        "format": "json",
        "prop": "extracts",
        "exintro": True,
        "explaintext": True,
        "titles": topic
    }
    try:
        response = requests.get(url, params=params)
        data = response.json()
        print(data)
        pages = data["query"]["pages"]
        page = next(iter(pages.values()))

        if "missing" in page:
            return None
        
        text = page.get("extract", "")

        if not text:
            return None
        
        try:
                parser = PlaintextParser.from_string(text, Tokenizer("english"))
                summarizer = TextRankSummarizer()
        
                summary = ""
        
                for sentence in summarizer(parser.document, sentences):
                    summary += str(sentence) + " "
        
                return summary.strip()
        
        except Exception:
            return text
    except Exception:
        return None
        

def get_wiki(topic, sentences=3):
    page = wiki.page(topic)

    if not page.exists():
        return None

    if is_disambiguation(page):
        return "Disambiguation page. Please provide a more specific topic."

    if not category_check(page):
        return "Flagged"

    text = page.summary

    try:
        parser = PlaintextParser.from_string(text, Tokenizer("english"))
        summarizer = TextRankSummarizer()

        summary = ""

        for sentence in summarizer(parser.document, sentences):
            summary += str(sentence) + " "

        return summary.strip()

    except Exception:
        return text

def is_disambiguation(page):
    for category in page.categories:
        if "disambiguation" in category.lower():
            return True

    return False