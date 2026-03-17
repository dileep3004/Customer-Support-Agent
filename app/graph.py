
from langgraph.graph import StateGraph, END

from .state import AgentState
from .tools import ticket_lookup, kb_lookup
from .llm import generate_answer,route_query, generic_answer
from .db import init_db

from langgraph.graph import StateGraph, END


def build_graph():

    init_db()

    graph = StateGraph(AgentState)

    # nodes
    graph.add_node("router", route_query)
    graph.add_node("generic_answer", generic_answer)

    graph.add_node("ticket_lookup", ticket_lookup)
    graph.add_node("kb_lookup", kb_lookup)
    graph.add_node("generate_answer", generate_answer)

    # entry point
    graph.set_entry_point("router")

    # conditional routing
    graph.add_conditional_edges(
        "router",
        lambda state: state["route"],
        {
            "generic": "generic_answer",
            "support": "ticket_lookup",
        },
    )

    # support flow
    graph.add_edge("ticket_lookup", "kb_lookup")
    graph.add_edge("kb_lookup", "generate_answer")

    # endings
    graph.add_edge("generic_answer", END)
    graph.add_edge("generate_answer", END)

    return graph.compile()
