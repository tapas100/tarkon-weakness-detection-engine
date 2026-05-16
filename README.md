# tarkon-weakness-detection-engine

The **Weakness Detection Engine** identifies learning gaps, recurring misconceptions, and knowledge weaknesses for each student using AI analysis of their interaction history.

---

## Responsibilities

- Analyse student answer history, session logs, and test results
- Detect concept-level weaknesses (e.g., "struggles with quadratic equations")
- Build and update a per-student weakness profile
- Prioritise weaknesses by severity, frequency, and curriculum dependency
- Feed weakness data to `tarkon-assignment-engine` for adaptive content
- Expose weakness heatmaps for `tarkon-teacher-platform`

---

## Tech Stack

| Layer        | Technology              |
|--------------|-------------------------|
| Language     | Python 3.12             |
| Framework    | FastAPI                 |
| ML           | scikit-learn, spaCy     |
| Graph        | NetworkX (concept graph)|
| Storage      | PostgreSQL + Redis cache|
| Testing      | pytest                  |

---

## Project Structure

```
src/
  __init__.py
  api.py
  config.py
  detectors/
    __init__.py
    concept_gap.py
    error_pattern.py
    frequency_analyser.py
    severity_scorer.py
  models/
    __init__.py
    weakness_profile.py
    concept.py
  services/
    __init__.py
    profile_service.py
    heatmap_service.py
  db/
    __init__.py
    session.py
    repositories.py
  utils/
    __init__.py
tests/
  test_concept_gap.py
  test_severity_scorer.py
docs/
Dockerfile
```

---

## API

| Method | Path                         | Description                          |
|--------|------------------------------|--------------------------------------|
| GET    | `/students/{id}/weaknesses`  | Get weakness profile for a student   |
| GET    | `/students/{id}/heatmap`     | Get concept heatmap                  |
| POST   | `/analyse`                   | Run weakness analysis on a session   |
| GET    | `/health`                    | Health check                         |

---

## Quick Start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.api:app --reload --port 9004
```

---

## License

MIT
