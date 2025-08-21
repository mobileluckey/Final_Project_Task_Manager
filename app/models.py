from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional, List, Dict
from pathlib import Path
from .db import get_conn, DEFAULT_DB_PATH

@dataclass
class Task:
    id: int
    title: str
    due_date: Optional[str]  # YYYY-MM-DD
    status: str              # 'open' or 'done'
    priority: int            # 1 (highest) .. 5 (lowest)
    created_at: str
    updated_at: str

def now_iso() -> str:
    # timezone-aware UTC datetime
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def create_task(title: str, due_date: Optional[str] = None, priority: int = 3, db_path: Path = DEFAULT_DB_PATH) -> int:
    conn = get_conn(db_path)
    with conn:
        cur = conn.execute(
            """
            INSERT INTO tasks (title, due_date, status, priority, created_at, updated_at)
            VALUES (?, ?, 'open', ?, ?, ?)
            """,
            (title, due_date, priority, now_iso(), now_iso()),
        )
        return cur.lastrowid

def list_tasks(status: Optional[str] = None, db_path: Path = DEFAULT_DB_PATH) -> List[Task]:
    conn = get_conn(db_path)
    q = "SELECT * FROM tasks"
    params = ()
    if status in ("open", "done"):
        q += " WHERE status = ?"
        params = (status,)
    # Sort: open first when mixed views handled at CLI, then priority ASC, then due date NULLS LAST, then id
    q += " ORDER BY priority ASC, (due_date IS NULL), due_date ASC, id ASC"
    rows = conn.execute(q, params).fetchall()
    return [Task(**dict(r)) for r in rows]

def mark_done(task_id: int, db_path: Path = DEFAULT_DB_PATH) -> bool:
    conn = get_conn(db_path)
    with conn:
        cur = conn.execute(
            "UPDATE tasks SET status='done', updated_at=? WHERE id=? AND status!='done'",
            (now_iso(), task_id),
        )
    return cur.rowcount > 0

def delete_task(task_id: int, db_path: Path = DEFAULT_DB_PATH) -> bool:
    conn = get_conn(db_path)
    with conn:
        cur = conn.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    return cur.rowcount > 0

def summary(db_path: Path = DEFAULT_DB_PATH) -> Dict[str, int]:
    conn = get_conn(db_path)
    open_count = conn.execute("SELECT COUNT(*) FROM tasks WHERE status='open'").fetchone()[0]
    done_count = conn.execute("SELECT COUNT(*) FROM tasks WHERE status='done'").fetchone()[0]
    total = open_count + done_count
    return {"total": total, "open": open_count, "done": done_count}
