import hashlib
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # في الإنتاج حدد دومين الواجهة فقط
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

users_db: dict[str, dict] = {}

class RegisterRequest(BaseModel):
    username: str
    password: str
    grade: str

@app.post("/register")
def register(payload: RegisterRequest):
    username = payload.username.strip()
    if username in users_db:
        raise HTTPException(status_code=400, detail="Username already exists")

    password_hash = hashlib.sha256(payload.password.encode()).hexdigest()
    users_db[username] = {
        "username": username,
        "password_hash": password_hash,
        "grade": payload.grade.strip(),
    }
    return {"message": "User registered", "username": username}
