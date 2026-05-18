#!/bin/sh
# 1. Create the secure user database directory
mkdir -p ~/.agate_node/vault/users

# 2. Initialize an empty local user ledger if it doesn't exist
USER_DB=~/.agate_node/vault/users/user_registry.json
if [ ! -f "$USER_DB" ]; then
    echo "[]" > "$USER_DB"
    echo "[+] Initialized local user registry database."
fi

# 3. Append user management routes into the FastAPI application layer
cat << 'INNER_EOF' >> app/main.py

# ==========================================
# LOCAL USER MANAGEMENT ARCHITECTURE LAYER
# ==========================================
import json
import os
from pydantic import BaseModel

USER_DB_PATH = os.path.expanduser("~/.agate_node/vault/users/user_registry.json")

class UserRegister(BaseModel):
    username: str
    password: str
    email: str

class UserLogin(BaseModel):
    username: str
    password: str

def load_users():
    if not os.path.exists(USER_DB_PATH):
        return []
    with open(USER_DB_PATH, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USER_DB_PATH, "w") as f:
        json.dump(users, f, indent=2)

@app.post("/api/v1/auth/register")
async def register_user(user: UserRegister):
    users = load_users()
    if any(u['username'] == user.username for u in users):
        raise HTTPException(status_code=400, detail="Username already registered.")
    
    # Secure storage model layout
    new_user = {
        "username": user.username,
        "email": user.email,
        "password_hash": hashlib.sha256(user.password.encode()).hexdigest(),
        "status": "ACTIVE"
    }
    users.append(new_user)
    save_users(users)
    return {"status": "SUCCESS", "message": f"User {user.username} registered locally."}

@app.post("/api/v1/auth/login")
async def login_user(user: UserLogin):
    users = load_users()
    hashed_password = hashlib.sha256(user.password.encode()).hexdigest()
    
    for u in users:
        if u['username'] == user.username and u['password_hash'] == hashed_password:
            return {
                "status": "AUTHENTICATED",
                "session_token": hashlib.sha256(f"{user.username}-{time.time()}".encode()).hexdigest()[:32]
            }
            
    raise HTTPException(status_code=401, detail="Invalid username or password.")
INNER_EOF

echo "[+] Successfully patched app/main.py with User Management endpoints."
