from langchain_tavily import TavilySearch
from dotenv import load_dotenv

load_dotenv()

def websearch(query: str) -> list[str]:
    """
    Perform a web search based on the given query.
    Use this function to find external resources or information on the web.
    
    :param str query: The search query string.
    :return: The search results as a string.
    :rtype: str
    """
    search_client = TavilySearch()
    res = search_client.invoke( # type: ignore
        input=query
    )

    filtered_res = [
        f"Relevant result #{i}: {item['content']}" 
        for i, item in enumerate(res["results"]) 
        if "content" in item
    ]

    return filtered_res