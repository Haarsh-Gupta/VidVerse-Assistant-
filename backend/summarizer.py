from langchain_core.prompts import PromptTemplate


SUMMARY_PROMPT = PromptTemplate(
    template="""
    Summarize the following YouTube video transcript in clear bullet points.
    Focus on the main topics and key takeaways.

    Transcript:
    {transcript}
    """,
    input_variables=['transcript']
)

def get_summary(transcript: str, llm) -> str:
    """Generates a summary from the provided transcript text."""
    if not transcript.strip():
        return "Transcript is empty, cannot summarize."

    try:
        prompt = SUMMARY_PROMPT.format(transcript=transcript)
        return llm.invoke(prompt).content
    except Exception as e:
        print(f"❌ Summarizer Error: {e}")
        return "An error occurred during summarization."