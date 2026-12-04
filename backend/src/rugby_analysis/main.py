from fastapi import FastAPI

app = FastAPI(title="Rugby Analysis API")

@app.get("/health")
def health():
    return {"status": "ok"}