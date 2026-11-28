from fastmcp import FastMCP
from practice import database_practice1 as db

mcp = FastMCP("employee_entry")

@mcp.tool()
def entries():
    """List all time entries in the database."""
    return db.show_entry()

@mcp.tool()
def text_normal():
    """Return a simple text message for Riya."""
    return "I am MCP Server and Riya is Gadhedu"


if __name__=="__main__":
    mcp.run()


# CLIENT_PORT=9974 npx @modelcontextprotocol/inspector python3 -m practice.mcp_practice1


# uv run fastmcp install claude-desktop mcp_practice1.py

# which uv


