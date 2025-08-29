from langchain_core.prompts import PromptTemplate

# Define the prompt as a constant for clarity and reuse
TOPIC_PROMPT = PromptTemplate(
    template="""
    Analyze the following YouTube transcript and break it down into distinct topic-based sections.
    For each section, provide a clear, concise title followed by the key points discussed within that topic.
    The output should be easy to read and structured logically.

    Transcript:
    {transcript}
    """,
    input_variables=['transcript']
)

def get_topics(transcript: str, llm) -> str:
    """
    Segments a transcript into distinct topics using an LLM.
    
    Args:
        transcript (str): The full text of the video transcript.
        llm: The initialized Language Model instance.

    Returns:
        str: A formatted string containing the segmented topics.
    """
    if not transcript or not transcript.strip():
        return "Transcript is empty, cannot segment topics."

    try:
        # Create the final prompt using the template
        prompt = TOPIC_PROMPT.format(transcript=transcript)
        # Invoke the language model
        return llm.invoke(prompt).content
    except Exception as e:
        print(f"❌ Topic Segmentation Error: {e}")
        return "An error occurred while segmenting the video topics."