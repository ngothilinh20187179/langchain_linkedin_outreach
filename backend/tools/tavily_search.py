from langchain_community.tools.tavily_search import TavilySearchResults

def get_profile_url_tavily(username: str):
    """Tool for searching LinkedIn profile page"""
    search = TavilySearchResults()
    result = search.run(tool_input=f"{username}") 
    return result[0]["url"] if result else None