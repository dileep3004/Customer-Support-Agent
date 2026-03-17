
from typing import TypedDict, Optional

class AgentState(TypedDict):
    query: str
    ticket_id: Optional[str]
    ticket_data: Optional[str]
    kb_docs: Optional[str]
    response: Optional[str]
    route: Optional[str]