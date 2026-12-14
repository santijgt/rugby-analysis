from fastapi import FastAPI
from rugby_analysis.api import matches

app = FastAPI(title="Rugby Analysis API", docs_url="/api/docs", openapi_url="/api/openapi.json")

@app.get("/api/health")
def health():
    return {"status": "ok"}

app.include_router(matches.router)