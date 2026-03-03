# 🤖 AI Doubt Solver (Semantic Search Engine)

An intelligent, persistent FAQ assistant built using **Semantic Search** principles. Unlike traditional keyword-based bots, this application understands user intent by comparing the mathematical "meaning" of questions using vector embeddings.



## 🚀 Features

* **Semantic Understanding**: Uses `Sentence-Transformers` to understand intent, not just exact keywords.
* **High-Performance Retrieval**: Powered by the **Endee Vector Database** for lightning-fast similarity matches.
* **Dockerized Database**: Easy setup via Docker for local vector storage.
* **Persistent History**: Saves your Q&A sessions to `chat_history.json` so your data survives page refreshes.
* **Detailed Insights**: Displays "Found Match" confirmation and real-time timestamps for every solved doubt.

## 🛠️ Tech Stack

* **Frontend**: [Streamlit](https://streamlit.io/)
* **Vector Database**: [Endee](https://endee.ai/)
* **Embedding Model**: `all-MiniLM-L6-v2` (384-dimensional dense vectors)
* **Environment**: Docker (for Endee Server)

---

## 🐳 Endee Database Setup (Localhost)

This project requires an active **Endee** instance running on your machine. Docker is the fastest way to set this up.

1. **Start the Endee Server**:
   Run the following command in your terminal to pull and start the database:
   ```bash
   docker run -d -p 8080:8080 endeeai/endee:latest