from youtube_assistant import YouTubeAssistant

if __name__ == "__main__":
    # This ID will come from your UI (e.g., Streamlit, FastAPI)
    VIDEO_ID = "IACy_jZUkiE" 

    # --- 1. Initialize the Assistant ---
    # This single line handles fetching the transcript and setting up the vector store.
    assistant = YouTubeAssistant(video_id=VIDEO_ID)

    # --- 2. Use the Assistant's Capabilities ---
    if assistant.is_ready:
        # Example: Ask a question
        question = "Hululu"
        # answer = assistant.ask(question)
        # print(f"\n❓ QUESTION: {question}\n🤖 ANSWER: {answer}")

        # # Example: Get a summary (no re-loading!)
        # summary = assistant.summarize()
        # print(f"\n📝 SUMMARY:\n{summary}")
        
        # # Example: Get Topics
        # topics = assistant.get_video_topics()
        # print(f"\n📋 TOPICS:\n{topics}")

        query = assistant.find_related_content(question)
        print(f"\n Here are you resources")
    else:
        print("Could not initialize the YouTube Assistant. Please check the video ID and try again.")


# from langchain_community.tools import DuckDuckGoSearchResults , DuckDuckGoSearchRun

# s1= DuckDuckGoSearchResults()
# s2 = DuckDuckGoSearchRun()

# res1 = s1.invoke("What is AGI , ASI and AJI")
# res2 = s2.invoke("What is AGI , ASI and AJI")


# print(f"\nRESULT 1 : \n{res1} \n\n")
# print(f"\nRESULT 2 : \n{res2} \n\n")