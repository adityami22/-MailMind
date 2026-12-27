# 📧 AI Email Assistant

An AI-powered Email Assistant built with **Python, LangChain, Groq, and RAG** to make email management smarter, faster, and more efficient.

The application helps users understand lengthy email conversations by automatically generating summaries, extracting important action items, identifying deadlines, and generating context-aware email replies.

It also implements **Hybrid Search**, combining semantic search and BM25 keyword search to retrieve relevant information from stored email conversations.

---

## 🚀 Features

### 1. Email Summarization
- Automatically summarizes lengthy email conversations.
- Extracts the most important information.
- Makes email threads easier to understand.

### 2. Action Item Extraction
- Identifies tasks and responsibilities from emails.
- Extracts important actions that need to be completed.
- Helps users keep track of pending work.

### 3. Deadline Extraction
- Identifies deadlines and important dates mentioned in emails.
- Helps users understand time-sensitive tasks.
- Extracts deadline-related information from conversations.

### 4. AI-Powered Reply Generation
- Generates context-aware email replies.
- Uses the email conversation as context.
- Helps users draft professional responses.

### 5. Human-in-the-Loop
- Allows users to review suggested replies.
- Users can approve a reply or request regeneration.
- Keeps the user in control of outgoing communication.

### 6. RAG-Based Email Retrieval
- Stores email conversation chunks in ChromaDB.
- Generates embeddings using Hugging Face embeddings.
- Retrieves relevant information from stored conversations.

### 7. Hybrid Search
Combines two retrieval techniques:

- **Semantic Search:** Finds relevant email content based on meaning.
- **BM25:** Finds relevant content using keyword matching.
- **Ensemble Retriever:** Combines retrieval results using Reciprocal Rank Fusion (RRF).

This improves the retrieval of relevant information from email conversations.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangChain | LLM application development |
| Groq | LLM inference |
| Hugging Face | Text embeddings |
| ChromaDB | Vector storage |
| BM25 | Keyword-based retrieval |
| Hybrid Search | Combined semantic and keyword retrieval |
| Recursive Character Text Splitter | Document chunking |
| Pydantic | Structured data validation |
| Python-dotenv | Environment variable management |

---

## 📂 Project Structure

```text
AI-Email-Assistant/
│
├── core/
│   ├── summarizer.py
│   ├── actionextract.py
│   ├── deadlineextractor.py
│   ├── suggestreply.py
│   └── vector.py
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

### 2. Navigate to the project directory

```bash
cd AI-Email-Assistant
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

### 5. Configure environment variables

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

### 6. Run the application

```bash
python main.py
```

---

## 🔍 How Hybrid Search Works

The application uses two retrieval methods to find relevant email information.

```text
                User Query
                    |
                    v
             Hybrid Retriever
                    |
          +---------+---------+
          |                   |
          v                   v
    Semantic Search        BM25 Search
       (ChromaDB)          (Keywords)
          |                   |
          v                   v
     Vector Results       BM25 Results
          |                   |
          +---------+---------+
                    |
                    v
          Ensemble Retriever
                    |
                    v
          Reciprocal Rank Fusion
                    |
                    v
          Relevant Email Chunks
```

Hybrid Search combines semantic understanding with keyword matching, helping retrieve relevant information even when the wording of a query differs from the original email.

---

## 🎯 Example Use Case

Imagine receiving a lengthy email conversation discussing project progress, decisions, and deadlines.

The AI Email Assistant can:

1. Generate a concise summary.
2. Extract important action items.
3. Identify the agreed project deadline.
4. Generate a professional reply.
5. Retrieve previous decisions using Hybrid Search.

This reduces the time required to manually read and manage lengthy email conversations.

---

## 🔮 Future Improvements

- FastAPI integration for backend APIs.
- PostgreSQL integration for email and user data.
- Cross-Encoder Reranking for better retrieval accuracy.
- RAG evaluation using RAGAS.
- Docker support for containerization.
- Email integration with Gmail API.
- Improved conversation history management.

---

## 📚 Learning Outcomes

Through this project, I explored and implemented:

- LLM integration using Groq.
- Prompt engineering with LangChain.
- Text summarization and information extraction.
- Retrieval-Augmented Generation (RAG).
- Vector databases and embeddings.
- BM25 keyword retrieval.
- Hybrid Search and Reciprocal Rank Fusion.
- Human-in-the-Loop workflows.

---

## 👨‍💻 Author

**Aditya**

GitHub: [@adityami2245](https://github.com/adityami2245)

---

⭐ If you find this project interesting, consider giving it a star!
