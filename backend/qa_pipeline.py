import os
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import PromptTemplate


# --- Configuration & Constants ---
VECTOR_DIR = "vectorstores"
os.makedirs(VECTOR_DIR, exist_ok=True)



# Prompt template for the chatbot
PROMPT_TEMPLATE = """
You are a helpful assistant designed to answer questions about a YouTube video.
Answer the user's question based ONLY on the context provided below.
If the information is not in the context, simply say "I don't know, Video doesn't have enought context."

Context:
{context}

Question:
{question}
"""

QA_PROMPT = PromptTemplate(template=PROMPT_TEMPLATE, input_variables=['context', 'question'])

def initialize_vectorstore(video_id: str, transcript: str , embedd) -> FAISS:
    """
    Builds and saves a FAISS vector store from the transcript.
    This function no longer fetches the transcript.
    """
    faiss_path = os.path.join(VECTOR_DIR, f"{video_id}_index")

    if os.path.exists(faiss_path):
        print(f"✅ Loading cached FAISS index for {video_id}")
        return FAISS.load_local(faiss_path, embedd, allow_dangerous_deserialization=True)

    print(f"🔧 Creating new FAISS index for {video_id}")
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = splitter.create_documents([transcript])
    
    vs = FAISS.from_documents(documents=docs, embedding=embedd)
    vs.save_local(faiss_path)
    return vs

def answer_from_vectorstore(vector_store: FAISS, question: str, llm) -> str:
    """Answers a question using the provided vector store and LLM."""
    retriever = vector_store.as_retriever(search_kwargs={'k': 5})
    docs = retriever.invoke(question)
    context = "\n\n".join(doc.page_content for doc in docs)

    if not context.strip():
        return "Could not find a relevant answer in the transcript."
        
    final_prompt = QA_PROMPT.format(context=context, question=question)
    return llm.invoke(final_prompt).content