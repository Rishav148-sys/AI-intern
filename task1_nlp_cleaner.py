import json
import re

STOP = {"the", "is", "on", "and", "do", "i", "my", "to", "from", "or", "can",
        "how", "what", "after", "a", "in", "of", "for", "are", "with", "many", "get"}


def clean_tickets(tickets):
    seen_ids = set()
    cleaned = []
    for ticket in tickets:
        if ticket["ticket_id"] in seen_ids:
            continue
        seen_ids.add(ticket["ticket_id"])
        query = ticket.get("query") or ""
        query = re.sub(r"<[^>]+>", " ", query)
        query = re.sub(r"\s+", " ", query).strip()
        if not query:
            continue
        cleaned.append({**ticket, "query": query})
    return cleaned


def stem(w):
    return re.sub(r"(?<!s)(ing|ed|s)$", "", w) if len(w) > 4 else w


def preprocess_text(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [stem(w) for w in words if w not in STOP]


if __name__ == "__main__":
    print(preprocess_text("How do I reset my VPN password?? Urgent!!"))
    print(preprocess_text("My laptop screen is flickering after the latest Windows update..."))
    print(preprocess_text("How many paid sick leave days do interns and full-time employees get?"))