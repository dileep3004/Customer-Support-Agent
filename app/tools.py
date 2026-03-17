
import re
from .db import get_ticket
from .kb import search_kb

def extract_ticket(query):
    match = re.search(r"TICKET-\d+", query)
    if match:
        return match.group(0)
    return None

def ticket_lookup(state):
    ticket_id = extract_ticket(state["query"])
    if not ticket_id:
        return {"ticket_id": None, "ticket_data": None}

    ticket = get_ticket(ticket_id)
    return {"ticket_id": ticket_id, "ticket_data": ticket}

def kb_lookup(state):
    docs = search_kb(state["query"])
    return {"kb_docs": docs}
