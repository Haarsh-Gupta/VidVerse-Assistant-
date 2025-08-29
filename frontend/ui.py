import streamlit as st
import requests
import re

# --- Page Configuration ---
st.set_page_config(
    page_title="YouTube AI Assistant",
    page_icon="🎥",
    layout="wide"
)

# --- App Title and Description ---
st.title("🎥 YouTube AI Assistant")
st.markdown("This app lets you chat with any YouTube video. Just provide a video URL, ask questions, get summaries, and discover related topics!")

# --- Backend URL ---
BACKEND_URL = "http://127.0.0.1:8000"

# --- Helper Function to Extract Video ID ---
def extract_video_id(url):
    """Extracts the YouTube video ID from a URL."""
    if "youtu.be" in url:
        return url.split("/")[-1].split("?")[0]
    if "youtube.com" in url:
        match = re.search(r"v=([^&]+)", url)
        if match:
            return match.group(1)
    return None

# --- Session State Initialization ---
if "messages" not in st.session_state:
    st.session_state.messages = []
if "video_id" not in st.session_state:
    st.session_state.video_id = ""

# --- Sidebar for Inputs ---
with st.sidebar:
    st.header("Configuration")
    
    # API Key Input
    api_key = st.text_input("Enter Google API Key:", type="password", help="Your API key is required to communicate with the AI models.")
    
    # YouTube URL Input
    youtube_url = st.text_input("YouTube Video URL:", placeholder="https://www.youtube.com/watch?v=...")

    if youtube_url:
        video_id = extract_video_id(youtube_url)
        if video_id:
            st.session_state.video_id = video_id
            st.image(f"http://img.youtube.com/vi/{video_id}/0.jpg", use_column_width=True)
            st.success(f"Loaded Video ID: {video_id}")
        else:
            st.error("Invalid YouTube URL. Please enter a valid URL.")

# --- Main App Layout ---
col1, col2 = st.columns([2, 1])

with col1:
    st.header("💬 Chat with the Video")

    # Display chat messages from history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("Ask a question about the video..."):
        # Display user message in chat message container
        with st.chat_message("user"):
            st.markdown(prompt)
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})

        # --- API Call to Backend ---
        if not st.session_state.video_id:
            st.error("Please provide a YouTube URL in the sidebar first.")
        elif not api_key:
            st.error("Please enter your Google API Key in the sidebar.")
        else:
            with st.spinner("Thinking..."):
                try:
                    response = requests.post(
                        f"{BACKEND_URL}/answer",
                        headers={"x-api-key": api_key},
                        json={"video_id": st.session_state.video_id, "question": prompt}
                    )
                    if response.status_code == 200:
                        answer = response.json()["answer"]
                        # Display assistant response in chat message container
                        with st.chat_message("assistant"):
                            st.markdown(answer)
                        # Add assistant response to chat history
                        st.session_state.messages.append({"role": "assistant", "content": answer})
                    else:
                        st.error(f"Error from API: {response.status_code} - {response.text}")
                except requests.exceptions.RequestException as e:
                    st.error(f"Failed to connect to the backend: {e}")

with col2:
    st.header("Video Tools")

    if st.button("📄 Get Video Summary"):
        if st.session_state.video_id and api_key:
            with st.spinner("Generating summary..."):
                try:
                    response = requests.post(
                        f"{BACKEND_URL}/summarize",
                        headers={"x-api-key": api_key},
                        json={"video_id": st.session_state.video_id}
                    )
                    if response.status_code == 200:
                        st.success("Summary:")
                        st.markdown(response.json()["summary"])
                    else:
                        st.error(f"Error: {response.text}")
                except requests.exceptions.RequestException as e:
                    st.error(f"Connection error: {e}")
        else:
            st.warning("Please provide a Video URL and API Key first.")

    if st.button("📋 Get Video Topics"):
        if st.session_state.video_id and api_key:
            with st.spinner("Extracting topics..."):
                try:
                    response = requests.post(
                        f"{BACKEND_URL}/topics",
                        headers={"x-api-key": api_key},
                        json={"video_id": st.session_state.video_id}
                    )
                    if response.status_code == 200:
                        st.success("Topics:")
                        st.markdown(response.json()["topics"])
                    else:
                        st.error(f"Error: {response.text}")
                except requests.exceptions.RequestException as e:
                    st.error(f"Connection error: {e}")
        else:
            st.warning("Please provide a Video URL and API Key first.")
            
    st.header("🌐 General Search")
    search_query = st.text_input("Find articles/videos on any topic:")
    if st.button("🔍 Search Resources"):
        if search_query and api_key:
            with st.spinner("Searching the web..."):
                try:
                    response = requests.post(
                        f"{BACKEND_URL}/search",
                        headers={"x-api-key": api_key},
                        json={"query": search_query}
                    )
                    if response.status_code == 200:
                        st.success("Found Resources:")
                        st.markdown(response.json()["resources"])
                    else:
                        st.error(f"Error: {response.text}")
                except requests.exceptions.RequestException as e:
                    st.error(f"Connection error: {e}")
        else:
            st.warning("Please provide a search query and API Key first.")