from langgraph.graph import StateGraph, START, END
from state import AgentState

from nodes.upload import upload_node
from nodes.extract import extract_node
from nodes.classify import classify_node
from nodes.summarize import summarize_node
from nodes.validate import validate_node
from nodes.hitl import hitl_node
from nodes.persist import persist_node

def build_graph():
    g = StateGraph(AgentState)

    g.add_node("upload", upload_node)
    g.add_node("extract", extract_node)
    g.add_node("classify", classify_node)
    g.add_node("summarize", summarize_node)
    g.add_node("validate", validate_node)
    g.add_node("hitl", hitl_node)
    g.add_node("persist", persist_node)

    g.add_edge(START, "upload")
    g.add_edge("upload", "extract")
    g.add_edge("extract", "classify")
    g.add_edge("classify", "summarize")
    g.add_edge("summarize", "validate")
    g.add_edge("validate", "hitl")
    g.add_edge("hitl", "persist")
    g.add_edge("persist", END)

    return g.compile()
