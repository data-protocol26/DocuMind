from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "COC Project API is running!"}