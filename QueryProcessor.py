from vectorstore import search_in_chroma
from llm import query_llm_with_context


def process_user_query(query: str):
    # Search the vector DB to find top matching chunks related to the user's question
    matched_chunks = search_in_chroma(query)

    # Send the user query and the search results (query + context) to the LLM for generating a response
    context = "\n\n".join(matched_chunks)
    generated_response = query_llm_with_context(query, context)
    print(generated_response)

if __name__ == "__main__":
    user_query = "What is the work timing policy?"
    process_user_query(user_query)