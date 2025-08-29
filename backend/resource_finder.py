import ast
from langchain_community.tools import DuckDuckGoSearchResults , DuckDuckGoSearchRun
from langchain_core.prompts import PromptTemplate

# --- 1. Define the Prompt ---
QUERY_REFINER_PROMPT = PromptTemplate(
    template="""
    Based on the user's original question, create a concise and effective search query to find related high-quality articles and tutorials.
    The query should be just a few keywords.

    Original question: "{question}"

    Search query:
    """,
    input_variables=['question']
)

# --- 2. Initialize the Search Tool ---
search_tool = DuckDuckGoSearchResults()
search_summary = DuckDuckGoSearchRun()


def find_external_resources(original_question: str, llm) -> str:
    """
    Refines a question, finds relevant articles, and returns a formatted list of links.
    """
    print("🧠 Refining question into a search query...")
    try:
        # --- 3. Refine the query with the LLM ---
        prompt = QUERY_REFINER_PROMPT.format(question=original_question)
        search_query = llm.invoke(prompt).content.strip()
        print(f"🔎 Searching the web for articles about: '{search_query}'...")

        # --- 4. Run a targeted search for articles ---
        article_query = f"{search_query} tutorial OR article"
        article_results_str = search_tool.invoke(article_query)
        summarized_result = search_summary.invoke(article_query)
        
        res = {
            "summary" : summarized_result,
            "citation" : article_results_str
        }
        
        if len(summarized_result) == 0 and len(article_query) == 0:
            return "Sorry, I couldn't find any relevant articles for that topic."

        return res

    except Exception as e:
        print(f"❌ Error during web search: {e}")
        return "Sorry, an error occurred while searching for external resources."