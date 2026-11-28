import sqlite3
import pprint as pp
from pathlib import Path

#1 Create a empty db and put iun a initilaize funnction to create a table and insert some data into it.

DB_PATH = Path(__file__).parent / "timetrack2.db" #Wise to keep it gloal so that it can be used in other functions as well.

# __file__ identifies the current Python file.

# Path(__file__).parent identifies the directory containing that file.

# Then / "timetrack2.db" adds the database filename.

def init_db():
    
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    #cursor = conn.cursor()
    return conn



def init_table():
    
    conn = init_db()
    conn.execute("""
    Create table if not exists time_entries2 (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        employee_name TEXT NOT NULL,
        project TEXT NOT NULL,
        entry_date TEXT NOT NULL,
        hours REAL NOT NULL,
        description TEXT NOT NULL DEFAULT ''
    )
    """)

    Current_rows = conn.execute("select *  from time_entries2").fetchall()

    if len(Current_rows) == 0:
        print("No rows found in the table.")
        conn.execute("""
        INSERT INTO time_entries2 (employee_name, project, entry_date, hours, description)
        VALUES ('Asha', 'Website Redesign', '2026-09-08', 5.5,""),
            ('Rahul', 'Website Redesign', '2026-09-08', 6,""),
                ('Asha', 'Website Redesign', '2026-09-09', 4,"")
                """)

    else:   
        print("Current_rows", len(Current_rows))

    conn.commit()
    conn.close()

    return f"Rows in the tables ,{len(Current_rows)} rows"

def show_entry()-> list[dict]:
    conn = init_db()
    all_entrries = conn.execute("select * from time_entries2").fetchall()
    all_entries_d = [dict(r) for r in all_entrries]
    conn.close()
    return all_entries_d

def employee_entries( employeename: str)-> tuple[list[dict], str]:
    conn = init_db()
    all_entries = conn.execute("select * from time_entries2 where  employee_name = ?", (employeename,)).fetchall()
    all_entries_d = [dict(row) for row in all_entries]
    total_entries = len(all_entries)
    text = f"Total entries for {employeename}: {total_entries}"
    conn.close()
    return all_entries_d , text


def get_project_total(projectname:str)-> int:
    conn = init_db()
    p_hrs = conn.execute("select project , sum(hours) as total_hours from time_entries2 where project = ? group by project" ,(projectname,)).fetchone()
    conn.close()
    return p_hrs['total_hours']


def add_entry(employee_name: str, project: str, entry_date: str, hours: float, description: str = "")->str:
    conn = init_db()
    conn.execute("INSERT INTO time_entries2 (employee_name, project, entry_date, hours, description) VALUES (?, ?, ?, ?, ?)",
                 (employee_name, project, entry_date, hours, description))
    conn.commit()
    conn.close()
    return f"Entry added successfully."
    

def update_description(entry_id: int, new_description: str):
    conn = init_db()
    conn.execute("update time_entries2 set description = ?  where id = ?", (new_description, entry_id))
    conn.commit()
    conn.close()
    return f"Description updated successfully."