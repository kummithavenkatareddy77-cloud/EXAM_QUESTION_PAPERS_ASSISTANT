# 📚 Exam Question Paper Assistant

An AI-powered **Retrieval-Augmented Generation (RAG)** application that helps students find relevant questions from previous-year examination question papers using natural language queries.

Built using Python, LangChain, Hugging Face embeddings, ChromaDB, Google Gemini, and Gradio.

## 🚀 Project Overview

The Exam Question Paper Assistant allows students to search through previous-year question papers by topic or year.

Instead of manually reading multiple PDF documents, users can enter a question such as:

- Show sorting algorithm questions.
- Find searching questions from 2024.
- Show dynamic programming questions.
- Find questions related to graph algorithms.

The application retrieves relevant document chunks using semantic similarity search and uses Google Gemini to generate a clean response containing question statements.

## ✨ Features

- **PDF Document Loading:** Automatically loads question papers from the `question_papers` folder.
- **Text Extraction:** Extracts text from PDF question papers using PyPDFLoader.
- **Text Chunking:** Splits documents into smaller chunks using RecursiveCharacterTextSplitter.
- **Text Embeddings:** Converts document chunks into vector embeddings using Hugging Face.
- **Vector Database:** Stores and retrieves document embeddings using ChromaDB.
- **Semantic Search:** Finds relevant questions based on the meaning of user queries.
- **Year-Based Filtering:** Supports filtering questions by examination year.
- **AI-Powered Responses:** Uses Google Gemini to generate question-focused responses.
- **Interactive Interface:** Provides a simple user interface using Gradio.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | RAG pipeline development |
| PyPDFLoader | PDF document loading |
| RecursiveCharacterTextSplitter | Text chunking |
| Hugging Face | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector database |
| Google Gemini | LLM integration |
| Gradio | User interface |

## 🏗️ RAG Architecture

The application follows a Retrieval-Augmented Generation workflow.

```text
         Question Paper PDFs
                  |
                  v
           PDF Loading
                  |
                  v
            Text Extraction
                  |
                  v
             Text Splitting
                  |
                  v
          Hugging Face Embeddings
                  |
                  v
              ChromaDB
           (Vector Storage)
                  |
                  |
       User enters a question
                  |
                  v
           Semantic Search
                  |
                  v
         Retrieve Relevant Chunks
                  |
                  v
            Google Gemini
                  |
                  v
          Generated Response
                  |
                  v
            Gradio Interface
```

## 📂 Project Structure

```text
EXAM_QUESTION_PAPERS_ASSISTANT/
│
├── app.py
├── requirements.txt
├── README.md
│
└── question_papers/
    ├── DAA_Sample_Paper_2023.pdf
    ├── DAA_Sample_Paper_2024.pdf
    └── DAA_Sample_Paper_2025.pdf
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/EXAM_QUESTION_PAPERS_ASSISTANT.git
```

### 2. Navigate to the project directory

```bash
cd EXAM_QUESTION_PAPERS_ASSISTANT
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Get your API key from Google AI Studio:

https://aistudio.google.com/apikey

Set the environment variable.

**Windows PowerShell:**
```powershell
$env:GOOGLE_API_KEY="YOUR_GEMINI_API_KEY"
```

**Linux / macOS:**
```bash
export GOOGLE_API_KEY="YOUR_GEMINI_API_KEY"
```

Never expose your API key in source code or commit it to GitHub.

### 6. Run the application

```bash
python app.py
```

Open the local Gradio URL displayed in your terminal, usually:

```text
http://127.0.0.1:10000
```

## 💡 Example Queries

Try these queries in the application:

| User Query | Expected Result |
|---|---|
| Show sorting questions | Relevant sorting questions |
| Find searching questions from 2024 | Relevant questions from 2024 |
| Show dynamic programming questions | Relevant dynamic programming questions |
| Find graph algorithm questions from 2025 | Relevant questions from 2025 |

*Results depend on the content of the available question papers and the retrieved document chunks.*

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| `GOOGLE_API_KEY` | API key used to access Google Gemini |

## 🧠 What I Learned

Through this project, I gained practical experience in:

- Understanding Retrieval-Augmented Generation (RAG).
- Working with Large Language Models (LLMs).
- Extracting and processing PDF documents.
- Creating text embeddings.
- Implementing semantic similarity search.
- Working with vector databases.
- Integrating Google Gemini with LangChain.
- Building AI applications using Gradio.

## 🔮 Future Improvements

- Improve retrieval accuracy and question extraction.
- Add subject-wise filtering.
- Support additional document formats.
- Improve source identification for retrieved questions.
- Optimize memory usage for deployment.
- Add support for more examination papers.

## 👨‍💻 Author

**Venkatareddy**

B.Tech Computer Science and Engineering

Interested in Full-Stack Development, Generative AI, LLMs, and AI-powered applications.

---

⭐ If you find this project useful, consider giving the repository a star!

