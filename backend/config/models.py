import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

# --- Load API Key ---
# This file will now be the single source of truth for the API key
load_dotenv() 
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("❌ GOOGLE_API_KEY not found. Make sure it's in your .env file.")

# --- Initialize and Share Models ---

# Main Language Model (for Q&A, summarization, etc.)
llm = ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    google_api_key=GOOGLE_API_KEY,
    temperature=0.3
)

# Embedding Model (for creating vector stores)
embedding_model = GoogleGenerativeAIEmbeddings(
    model='models/embedding-001',
    google_api_key=GOOGLE_API_KEY
)

print("✅ Models initialized successfully.")