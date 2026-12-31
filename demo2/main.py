from fastapi import FastAPI, HTTPException

app = FastAPI(title="FastAPI CI Demo")

# Hard-coded data, so no database is needed
USERS = {
    1: {"id": 1, "name": "Asha", "role": "admin2"},
    2: {"id": 2, "name": "Ravi", "role": "developer"},
}


@app.get("/")
def health_check():
    return {"status": "ok"}


@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in USERS:
        raise HTTPException(status_code=404, detail="User not found")
    return USERS[user_id]
