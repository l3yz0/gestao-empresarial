from fastapi import FastAPI

app = FastAPI(title="Meu Backend")


@app.get("/")
def read_root():
    return {"status": "ok"}
