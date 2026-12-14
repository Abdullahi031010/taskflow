from fastapi import FastAPI

app = FastAPI(title="Taskflow")


@app.get("/health")
def health():
    return {"status": "ok"}