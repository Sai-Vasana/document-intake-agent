from state import AgentState

def validate_node(state: AgentState):
    errors = []
    if not state.document_type:
        errors.append("Missing classification")
    if not state.summary:
        errors.append("Missing summary")
    state.validation_errors = errors
    return state
