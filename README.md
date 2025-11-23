# 🤖 AI Assistant Service – Senior AI Engineer Implementation

Dokumentasi ini menjelaskan arsitektur, alur data, serta cara menjalankan **AI Assistant Service** yang terdiri dari fitur:  
- Upload dokumen  
- Indexing dokumen  
- Embedding  
- Retrieval  
- Chat Query (RAG-based)   

Dokumen ini disusun berdasarkan desain dan pembahasan dari “**Senior AI Engineer**” session.

---

# 🚀 Teknologi & Tools yang Digunakan
- **Python FastAPI** – Backend API
- **LangChain** – Document loader, text splitter, vector store wrapper
- **OpenAI API / Embedding model** – Untuk membuat embedding
- **ChromaDB / FAISS** – Vector database
- **PyMuPDF (fitz)** – File reader untuk PDF/TXT
- **React/Next.js** – Untuk frontend konsumsi API
- **React Query** – Data fetching (history chat, query RAG)


---

