from fastapi import FastAPI

app = FastAPI(title="Rugby Analysis API")

okReturn = {"status":"ok"}

@app.get("/health")
def health():
    return okReturn