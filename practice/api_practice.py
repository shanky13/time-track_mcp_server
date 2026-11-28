from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from practice import database_practice1 as db

app  = FastAPI()

db.init_table()

print(db.DB_PATH)

@app.get("/api/v1/entries")
def entries():
    return db.show_entry()

# so this is fine but we need to make sure we are sending the json back for API in a better way

# @app.get("/api/v1/entries/{employeename}")
# def employee_entry(employeename: str):
#     return db.employee_entries( employeename=employeename)

# Better way to do this is to return a dictionary with the employee name and the entries and the total count of entries for that employee

@app.get("/api/v1/entries/{employeename}")
def employee_entry(employeename: str):

    entries, message = db.employee_entries(
        employeename=employeename
    )

    return {
        "employee_name": employeename,
        "total_entries": len(entries),
        "message": message,
        "entries": entries
    }

#Messing thus kept a,bc,d etc ideally should be intutive names but for now we will keep it like this and then we will change it later on to be more intuitive and also since we have not used pydantic variable type are messed up so anyone can put int in place of str and will work

@app.post("/api/v1/entries")
def create_entry(a: str, b: str, c: str, d: float, e: str = "")->dict:
    entry = db.add_entry(employee_name = a, project = b,entry_date = c, hours = d, description = e)
    return {
        "message": entry
    }   
# uvicorn main_to_understand:app --port 9998

# uv run uvicorn main_to_understand:app --port 9998 -reload
# http://127.0.0.1:9998/docs ------> Open swagger page, port should be right.





#with pydantic implementation we can use the below snippet

# class TimeEntry(BaseModel):
#     employee_name: str
#     project: str
#     entry_date: str
#     hours: float
#     description: str = ""

# @app.post("/api/v1/entries")
# def create_entry(entry: TimeEntry):

#     result = db.add_entry(
#         employee_name=entry.employee_name,
#         project=entry.project,
#         entry_date=entry.entry_date, #way to access pydantic model attributes
#         hours=entry.hours, #way to access pydantic model attributes
#         description=entry.description #way to access pydantic model attributes
#     )

#     return {
#         "message": result,
#         "employee_name": entry.employee_name,
#         "project": entry.project
#     }