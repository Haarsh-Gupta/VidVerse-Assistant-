import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# --- Centralized Imports from your project ---
from utils.transcript import get_transcript
from qa_pipeline import initialize_vectorstore, answer_from_vectorstore
from summarizer import get_summary
from topic_segmenter import get_topics 
from config.models import llm , embedding_model

class YouTubeAssistant:
    """
    Manages a session for a single YouTube video, fetching data once
    and reusing it for various tasks like Q&A, summarization, etc.
    """
    def __init__(self, video_id: str):
        print(f"🤖 Initializing assistant for video ID: {video_id}")
        self.video_id = video_id
        self.llm = llm
        self.embedd = embedding_model
        self.transcript = None
        self.vector_store = None
        self.is_ready = False
        self._initialize()

    def _initialize(self):
        """Private method to fetch transcript and build vector store once."""
        # 1. Fetch transcript (this is the only time it's called)
        self.transcript = get_transcript(self.video_id)
        
        if not self.transcript:
            print(f"❌ Critical: Could not fetch transcript for {self.video_id}. Assistant is offline.")
            return

        # 2. Build the vector store for Q&A
        self.vector_store = initialize_vectorstore(self.video_id, self.transcript , self.embedd)
        
        self.is_ready = True
        print(f"✅ Assistant for video '{self.video_id}' is ready.")

    def ask(self, question: str) -> str:
        """Handles Q&A by using the pre-loaded vector store."""
        if not self.is_ready:
            return "Assistant is not ready. Transcript was not loaded."
        return answer_from_vectorstore(self.vector_store, question, self.llm)

    def summarize(self) -> str:
        """Generates a summary using the pre-loaded transcript."""
        if not self.is_ready:
            return "Assistant is not ready. Transcript was not loaded."
        # Pass the LLM and transcript to the summarizer function
        return get_summary(self.transcript , self.llm)
    
    def get_video_topics(self) -> str:
        """Generates topics using the pre-loaded transcript."""
        if not self.is_ready:
            return "Assistant is not ready. Transcript was not loaded."
        return get_topics(self.transcript , self.llm) # Assuming implementation
