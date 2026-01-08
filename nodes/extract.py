import pdfplumber
from PIL import Image
import pytesseract
from state import AgentState

def extract_node(state: AgentState):
    path = state.file_path.lower()

    if path.endswith(".pdf"):
        text = ""
        with pdfplumber.open(state.file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        state.raw_text = text.strip()

    elif path.endswith((".png", ".jpg", ".jpeg")):
        image = Image.open(state.file_path)
        state.raw_text = pytesseract.image_to_string(image)

    else:
        raise ValueError("Unsupported file type")

    return state
