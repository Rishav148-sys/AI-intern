import logging
import sys

import requests

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

URL = "https://jsonplaceholder.typicode.com/posts"
FALLBACK = [
    {"doc_id": 1, "title": "Mock doc 1", "content": "Fallback content one.", "word_count": 3},
    {"doc_id": 2, "title": "Mock doc 2", "content": "Fallback content two.", "word_count": 3},
]


def fetch_posts(url=URL):
    logging.info("Request started: %s", url)
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        docs = [
            {
                "doc_id": p["id"],
                "title": p["title"].strip(),
                "content": p["body"].replace("\n", " ").strip(),
                "word_count": len(p["body"].split()),
            }
            for p in response.json()[:5]
        ]
        logging.info("Request succeeded: %d posts fetched", len(docs))
        return docs
    except requests.exceptions.Timeout:
        logging.warning("Request timed out.")
    except requests.exceptions.ConnectionError:
        logging.warning("Connection error (offline or bad URL).")
    except requests.exceptions.HTTPError as e:
        logging.warning("HTTP error: %s", e)
    except (ValueError, KeyError) as e:
        logging.warning("Unexpected response format: %s", e)
    logging.warning("Using fallback documents.")
    return FALLBACK


if __name__ == "__main__":
    for doc in fetch_posts(sys.argv[1] if len(sys.argv) > 1 else URL):
        print(doc)