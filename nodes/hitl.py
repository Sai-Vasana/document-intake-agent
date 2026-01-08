from state import AgentState

def hitl_node(state: AgentState):
    # Default: NOT approved yet
    state.approved = False
    return state

