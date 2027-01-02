from fastapi import FastAPI
from pydantic import BaseModel
from backend.database import create_table
from fastapi.middleware.cors import CORSMiddleware
from backend.routes.documents import router as documents_router

app = FastAPI()
create_table()
app.include_router(documents_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {"message": "Working"}
