import json
import re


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


if __name__ == "__main__":
    with open("data/support_tickets.json") as f:
        tickets = json.load(f)
    for t in clean_tickets(tickets):
        print(t["ticket_id"], "|", t["query"])