# Python Modules, Imports & `__name__ == "__main__"` — Quick Reference

## 1. How Python Sees Your File (Script vs. Module)

| Execution Style | Command Example | How Python Treats It | Import Behavior |
| :--- | :--- | :--- | :--- |
| **File Path** *(slashes + `.py`)* | `python practice/my_file.py` | Standalone script (`__package__ = None`) | Relative imports (`from . import helper`) **fail** with `ImportError`. |
| **Module Mode** *(`-m` + dots)* | `uv run python -m practice.my_file` | Package module (`__package__ = "practice"`) | Both package (`from practice import ...`) and relative (`from . import ...`) imports **work**. |

* **Rule 1:** Always run commands from the outer project root (`timetrack/`), never `cd` inside `practice/`.
* **Rule 2:** Never add `.py` when using `-m` (writing `practice.my_file.py` tells Python to look for a `.py` submodule).

---

## 2. Import Best Practices

* **Default to explicit package imports with an alias:**
  ```python
  from practice import database_practice1 as db  # Prevents name collisions & stays readable
  ```
* **Use `from ... import ...` only for 1–2 specific constants or helpers:**
  ```python
  from practice.database_practice1 import DB_PATH
  ```
* **Include `__init__.py` in package folders:** Can be an empty file; marks the folder as a Python package.
* **Group imports in 3 PEP 8 blocks at the top of each file:**
  ```python
  # 1. Standard library
  import sqlite3
  from pathlib import Path

  # 2. Third-party packages
  from fastapi import FastAPI
  from fastmcp import FastMCP

  # 3. Local project modules
  from practice import database_practice1 as db
  ```
* **Keep top-level code clean:** Python executes all unindented top-level lines immediately upon `import`. Never put database writes, network calls, or test runs at the top level.

---

## 3. Understanding `__name__ == "__main__"`

Every Python file has a built-in `__name__` variable:
* **Run directly** (`python -m practice.my_file`) → `__name__ == "__main__"`
* **Imported** (`import practice.my_file` or via `uvicorn`) → `__name__ == "practice.my_file"`

### When It IS Required (CLI Scripts & Test Runners)
Wrap execution logic inside `def main():` and guard it so importing the file never accidentally runs duplicate database writes or side effects:
```python
def main():
    # Your script workflow here
    pass

if __name__ == "__main__":
    main()
```

### When It Is NOT Required (FastAPI & Library Modules)
* Decorators like `@app.get(...)` and `@app.post(...)` only **register** functions; nothing runs until an HTTP request arrives.
* `uvicorn practice.api_practice:app` imports the module rather than running it as `__main__`, so code inside `if __name__ == "__main__":` would be skipped anyway.

---

## 4. Safe File Paths (`pathlib`)

Always anchor local files (such as SQLite `.db` files) to the script's own directory rather than the terminal's current working directory:
```python
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "timetrack2.db"
```

---

## 5. Run Command Cheatsheet (From Root `timetrack/`)

```bash
# 1. CLI / Demo Script
uv run python -m practice.main_practice1

# 2. FastAPI Server (Swagger UI at http://127.0.0)
uv run uvicorn practice.api_practice:app --port 9998 --reload

# 3. MCP Inspector
CLIENT_PORT=9972 npx @modelcontextprotocol/inspector uv run python -m practice.mcp_practice1
```
