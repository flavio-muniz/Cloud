from fastapi import FastAPI

app = FastAPI()

@app.get("/auth/me")
def read_root():
    return {"status": "Hello World"}
