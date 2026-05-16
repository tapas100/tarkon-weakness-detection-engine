from fastapi import FastAPI

app = FastAPI(title="Tarkon Weakness Detection Engine", version="0.1.0")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "service": "tarkon-weakness-detection-engine"}


@app.get("/students/{student_id}/weaknesses")
async def get_weaknesses(student_id: str) -> dict:
    raise NotImplementedError("Weakness detection engine not yet implemented")
