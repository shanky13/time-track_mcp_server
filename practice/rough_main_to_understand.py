# from fastapi import FastAPI
# from fastapi.staticfiles import StaticFiles


# import database as db

# db.init_db() # Initialize the database and seed it with initial data if empty

# app = FastAPI(title="TimeTrack", description="A simple time tracking app with REST and MCP endpoints.", version="1.0.0")

# @app.get("/api/entries")
# def api_list_all_entries():
#     """List all time entries in the database."""
#     return db.list_all_entries()


# from fastmcp import FastMCP
# mcp = FastMCP("TimeTrack")

# @mcp.tool
# def log_time(employee_name: str, project: str, entry_date: str, hours: float, description: str = "") -> dict:
#     """Log a time entry. entry_date must be YYYY-MM-DD. Shows up on the website immediately."""
#     return db.log_time(employee_name, project, entry_date, hours, description)



import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "timetrack.db"




conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
print("if works It will show here")
row_print = conn.execute("select * from time_entries").fetchone()
print("row_print", row_print[0])
conn.close()    



if __name__ =="__main__":
    print("Starting FastAPI server...")
    #mcp.run()


# from fastapi import FastAPI
# app = FastAPI()

# @app.get("/api/entries")
# def voters():
#     return {"messages": "Sir Happened , All voters deleted"}

