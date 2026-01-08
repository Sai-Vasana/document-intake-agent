from graph import build_graph
from state import AgentState
from db.crud import get_document_by_name

def upload_document():
    print("🚀 Starting backend document intake test...")

    # Build LangGraph agent
    app = build_graph()

    # IMPORTANT: File name & path must match your folder
    state = AgentState(
        file_name="ELL_claim_form_replicated.pdf",
        file_path="sample_docs/ELL_claim_form_replicated.pdf"
    )

    # Invoke LangGraph pipeline
    app.invoke(state)

    print("✅ Document processing completed")

def query_document():
    print("\n🔍 Fetching document from database...\n")

    doc = get_document_by_name("ELL_claim_form_replicated.pdf")

    if not doc:
        print("❌ Document not found in DB")
        return

    print("📄 Document Found")
    print("File Name:", doc.file_name)
    print("Document Type:", doc.document_type)
    print("Summary:\n", doc.summary)
    print("Validation Errors:", doc.validation_errors)
    print("Approved:", doc.approved)

if __name__ == "__main__":
    upload_document()
    query_document()
