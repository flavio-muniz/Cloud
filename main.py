from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"msg": "API online no Render!"}

@app.get("/auth/me")
def auth_me():
    return {"status": "Hello World"}
