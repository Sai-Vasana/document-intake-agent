from llm.ollama_llm import get_llm
from state import AgentState

def classify_node(state: AgentState):
    llm = get_llm()
    prompt = f"Classify document:\n{state.raw_text[:2000]}"
    state.document_type = llm.invoke(prompt).strip()
    return state
