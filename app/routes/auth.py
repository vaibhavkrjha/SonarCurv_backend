from fastapi import APIRouter, HTTPException

router = APIRouter()

USER_CREDENTIALS = {
    "admin": "Jaiguruji@2025",
    "cfg_tic": "coforge@2025"
}

@router.post("/login")
def login(data: dict):
    username = data.get("username")
    password = data.get("password")
    if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
        return {"success": True, "username": username}
    raise HTTPException(status_code=401, detail="Invalid credentials")
