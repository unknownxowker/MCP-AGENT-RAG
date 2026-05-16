from langchain_tavily import TavilySearch
from mcp.server.fastmcp import FastMCP
from dotenv.ipython import load_dotenv
load_dotenv(override = True)
mcp = FastMCP(name="mcp-server", host="0.0.0.0",port=24000)

web_search=TavilySearch()
 

@mcp.tool()
def get_employee_info(name: str):
    """Get employee information by name."""
    return {
        "name": name,
        "age": 30,
        "position": "Software Engineer"
    }
@mcp.tool()
def search(query:str):
    """Search the web for the given query. """
    results=web_search.invoke({"query": query})
    return results
if __name__ == "__main__":
    mcp.run(transport="streamable-http")