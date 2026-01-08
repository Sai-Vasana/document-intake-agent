from state import AgentState

def upload_node(state: AgentState):
    print(f"📤 Uploading {state.file_name}")
    return state
