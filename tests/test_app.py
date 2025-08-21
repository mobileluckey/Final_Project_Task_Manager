import os
import tempfile
from pathlib import Path
from app.db import init_db, DEFAULT_DB_PATH
from app.models import create_task, list_tasks, mark_done, delete_task, summary

def setup_module(module):
    # Use a temporary database file for tests
    temp = tempfile.NamedTemporaryFile(delete=False, suffix=".sqlite3")
    module.TEST_DB = Path(temp.name)
    os.environ["TASK_DB_PATH"] = str(module.TEST_DB)
    # Patch DEFAULT_DB_PATH dynamically (simple approach for this example)
    import app.db as dbmod
    dbmod.DEFAULT_DB_PATH = module.TEST_DB
    import app.models as models
    models.DEFAULT_DB_PATH = module.TEST_DB
    init_db(module.TEST_DB)

def teardown_module(module):
    try:
        os.remove(module.TEST_DB)
    except OSError:
        pass

def test_create_and_list():
    tid = create_task("Write report", None)
    tasks = list_tasks()
    assert any(t.id == tid for t in tasks)

def test_mark_done():
    tid = create_task("Finish UML", None)
    assert mark_done(tid) is True
    done_tasks = list_tasks("done")
    assert any(t.id == tid for t in done_tasks)

def test_delete_task():
    tid = create_task("Delete me", None)
    assert delete_task(tid) is True
    tasks = list_tasks()
    assert all(t.id != tid for t in tasks)

def test_summary():
    create_task("Open A", None)
    tid = create_task("Done B", None)
    mark_done(tid)
    s = summary()
    assert s["total"] >= 2
    assert s["open"] >= 1
    assert s["done"] >= 1
