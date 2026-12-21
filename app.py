
import os
import glob
import re
import gradio as gr

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage


# 1. Load PDF files

pdf_files = glob.glob("question_papers/*.pdf")

if not pdf_files:
    raise ValueError("No PDF files found in question_papers folder.")

docs = []

for file_path in pdf_files:
    loader = PyPDFLoader(file_path)
    pdf_docs = loader.load()

    year_match = re.search(r"20\d{2}", os.path.basename(file_path))
    year = year_match.group() if year_match else "Unknown"

    for doc in pdf_docs:
      doc.metadata["year"] = year
      doc.metadata["source"] = os.path.basename(file_path)

    docs.extend(pdf_docs)

print("PDF files loaded:", len(pdf_files))
print("Total pages:", len(docs))


# 2. Split documents into chunks

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

all_splits = text_splitter.split_documents(docs)

print("Total chunks:", len(all_splits))


# 3. Create Hugging Face embeddings

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding model initialized!")


# 4. Store documents in ChromaDB

vector_store = Chroma.from_documents(
    documents=all_splits,
    embedding=embedding_model,
    collection_name="question_paper_assistant"
)

print("Documents stored in ChromaDB!")


# 5. Connect Gemini using environment variable

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is not configured.")

model = init_chat_model(
    model="google_genai:gemini-2.5-flash",
    api_key=GOOGLE_API_KEY
)

print("Gemini connected successfully!")


# 6. Question answering function

def ask_question(question):

    if not question.strip():
        return "Please enter a question."

    # Detect year from user query
    year_match = re.search(r"20\d{2}", question)
    selected_year = year_match.group() if year_match else None

    # Retrieve relevant documents
    search_kwargs = {"k": 10}

    if selected_year:
        search_kwargs["filter"] = {"year": selected_year}

    retrieved_docs = vector_store.similarity_search(
        question,
        **search_kwargs
    )

    if not retrieved_docs:
        return "No matching questions found."

    # Prepare context
    context = ""

    for doc in retrieved_docs:
        filename = os.path.basename(
            doc.metadata.get("source", "Unknown")
        )

        context += (
            f"Paper: {filename}\n"
            f"Year: {doc.metadata.get('year', 'Unknown')}\n"
            f"Content: {doc.page_content}\n\n"
        )

    # Generate response using Gemini
    messages = [
        SystemMessage(content=(
            "You are a Question Paper Assistant.\n"
            "Find actual questions from the provided question papers.\n"
            "Return only the question statements.\n"
            "Do not provide introductions, explanations or summaries.\n"
            "Do not invent or modify questions.\n"
            "If no matching questions are found, say so.\n\n"
            f"Question paper content:\n{context}"
        )),
        HumanMessage(content=question)
    ]

    response = model.invoke(messages)

    content = response.content

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        return "\n".join(
            item.get("text", "")
            for item in content
            if isinstance(item, dict) and item.get("type") == "text"
        ).strip()

    return str(content)


# 7. Gradio interface

demo = gr.Interface(
    fn=ask_question,
    inputs=gr.Textbox(
        lines=3,
        label="Ask a Question",
        placeholder="Example: Show sorting questions from 2024"
    ),
    outputs=gr.Textbox(
        lines=15,
        label="Question Paper Results"
    ),
    title="Exam Question Paper Assistant",
    description="Ask questions about previous-year question papers."
)


# 8. Launch application

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
