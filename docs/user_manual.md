# User Manual — Task Manager

## Install
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

## Initialize Database
```bash
python -m app.cli init-db
```

## Add a Task
```bash
python -m app.cli add "Write final report" --due 2025-08-20
```

## List Tasks
```bash
python -m app.cli list
python -m app.cli list --status open
python -m app.cli list --status done
```

## Mark Done
```bash
python -m app.cli done 1
```

## Delete Task
```bash
python -m app.cli del 1
```

## Summary
```bash
python -m app.cli report
```
