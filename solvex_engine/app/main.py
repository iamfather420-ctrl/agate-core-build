import uuid
import time
from typing import Dict, List, Optional
from fastapi import FastAPI, Header, HTTPException, Depends, status
from pydantic import BaseModel, Field
from datetime import datetime
import os

app = FastAPI(title="SolveX API", version="1.0.0", description="Modular Decentralized Deployment Pipeline API")

class TransactionDB:
    jobs: Dict[str, dict] = {}
    solutions: Dict[str, dict] = {}
    keys: Dict[str, str] = {}

db = TransactionDB()

ENV_PROD_KEY = os.environ.get("SOLVEX_MASTER_NODE_KEY", "SX-PROD-992837465")
VALID_API_KEYS = [ENV_PROD_KEY, "SX-ADMIN-110293847"]

async def authenticate_api(x_api_key: str = Header(...)):
    if x_api_key not in VALID_API_KEYS:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
    return x_api_key

class JobCreate(BaseModel):
    title: str
    encrypted_content: str
    target_node: str

class JobResponse(BaseModel):
    jobId: str
    title: str
    status: str
    created_at: str

class SolutionCreate(BaseModel):
    jobId: str
    payment_token: str
    amount: float

class SolutionResponse(BaseModel):
    solutionId: str
    jobId: str
    decryption_key: str
    status: str
    timestamp: str

@app.get("/api/v1/health")
async def get_health():
    return {"status": "online", "version": "1.0.0", "layer": "SOLVEX-TRANSACTION"}

@app.post("/api/v1/solutions", response_model=SolutionResponse, dependencies=[Depends(authenticate_api)])
async def create_solution(data: SolutionCreate):
    stripe_live_key = os.environ.get("STRIPE_LIVE_KEY", "")
    valid_format = False
    
    if stripe_live_key and stripe_live_key != "sk_live_FALLBACK":
        if data.payment_token.startswith("pi_") or data.payment_token.startswith("tok_"):
            valid_format = True
    else:
        if data.payment_token.startswith("tok_"):
            valid_format = True

    if not valid_format:
        raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED, detail="Transaction verification failed: Invalid transaction token")
    
    solution_id = f"SOL-{uuid.uuid4().hex[:8].upper()}"
    released_key = f"CS-SHIELD-{uuid.uuid4().hex[:12].upper()}"
    
    new_solution = {
        "solutionId": solution_id,
        "jobId": data.jobId,
        "decryption_key": released_key,
        "status": "COMPLETED",
        "timestamp": datetime.utcnow().isoformat()
    }
    
    db.solutions[solution_id] = new_solution
    db.keys[solution_id] = released_key
    return SolutionResponse(**new_solution)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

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
