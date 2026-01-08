from llm.ollama_llm import get_llm
from state import AgentState

def summarize_node(state: AgentState):
    llm = get_llm()
    prompt = f"Summarize in bullet points:\n{state.raw_text[:3000]}"
    state.summary = llm.invoke(prompt)
    return state
