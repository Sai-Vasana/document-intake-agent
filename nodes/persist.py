from db.crud import create_or_update_document
from state import AgentState

def persist_node(state: AgentState):
    create_or_update_document({
        "file_name": state.file_name,
        "raw_text": state.raw_text,
        "document_type": state.document_type,
        "summary": state.summary,
        "validation_errors": str(state.validation_errors),
        "approved": state.approved
    })
    print("💾 Document saved/updated in DB")
    return state
