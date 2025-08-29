# 🎥 YouTube AI Assistant

This project is a powerful AI-powered chatbot that allows you to have conversations with any YouTube video. You can ask questions about the video's content, get instant summaries, see a breakdown of the main topics, and even find related articles and videos on the web.

This application is built with a FastAPI backend for AI processing and a Streamlit frontend for a user-friendly chat interface.

---

## ✨ Features

- **Interactive Chat**: Ask questions in natural language about the video content.
- **Video Summarization**: Get a concise, AI-generated summary of the entire video.
- **Topic Segmentation**: Automatically identify and list the main topics discussed in the video.
- **Resource Finder**: Find related articles and YouTube videos on any topic using a general web search.
- **Efficient Caching**: The backend caches video transcripts to ensure fast responses for subsequent requests.
- **Clean UI**: A simple and intuitive chat interface built with Streamlit.

---

## 🛠️ Tech Stack

- **Backend**: FastAPI, LangChain, Google Gemini, `yt-dlp`
- **Frontend**: Streamlit
- **Deployment**: Ready for deployment on platforms like Render (backend) and Streamlit Community Cloud (frontend).

---

## 🚀 Getting Started

Follow these instructions to set up and run the project locally.

### Prerequisites

- Python 3.10+
- A Google API Key with the Gemini API enabled.

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd <your-repository-folder>
```

### 2.Set Up the Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
```

### 3.Install the required Python packages:

```bash
pip install -r requirements.txt
```
### 4.Enviornment Variables

Create a .env file in the backend directory and add your Google API key. This is mainly for local testing.

```bash
cd backend/.env
GOOGLE_API_KEY="your_google_api_key_here"
```

### 5.Set Up the Frontend

Navigate to the frontend directory and install its requirements (it's good practice to have a separate requirements.txt here too).

```bash
cd ../frontend
# You can use the same virtual environment or create a new one
pip install -r requirements.txt
```

## ▶️ How to Run the Application
You need to run the backend and frontend in two separate terminal windows.

### Terminal 1: Start the FastAPI Backend
Navigate to your backend folder and run Uvicorn:

```bash
cd backend
uvicorn main:app --reload
```
The API will be available at http://127.0.0.1:8000. You can see the interactive API documentation at http://127.0.0.1:8000/docs.

### Terminal 2: Start the Streamlit Frontend
Navigate to your frontend folder and run Streamlit:

```bash
cd frontend
streamlit run app.py
```

Your user interface will now be running, typically at http://localhost:8501. Open this URL in your browser to start using the application.