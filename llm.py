from langchain_cohere import ChatCohere
from dotenv import load_dotenv
import os

load_dotenv()

client = ChatCohere(cohere_api_key=os.getenv("COHERE_API_KEY"))

def query_llm_with_context(query: str, context: str):
    system_content = """You are a helpful assistant for answering user queries based on provided context. 
    Use the context to provide accurate and relevant answers. Do not make assumptions beyond the context provided.
    If the context does not contain enough information to answer the query, 
    let the user know that you cannot provide an answer based on the given context.
    """
    
    full_prompt = f"{system_content}\n\nQuery: {query}\n\nContext:\n{context}"
    response = client.invoke(full_prompt)
    
    return response.content
