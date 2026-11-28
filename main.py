import os
import secrets
import sqlite3
from datetime import datetime, timedelta, timezone
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

DB = os.getenv("DATABASE_PATH", "keys.db")
ADMIN_SECRET = os.getenv("ADMIN_API_SECRET", "CHANGE_THIS_BEFORE_DEPLOY")
app = FastAPI(title="RUSYA BEU Activation API")

def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS keys (
            code TEXT PRIMARY KEY,
            days INTEGER NOT NULL,
            created_at TEXT NOT NULL,
            activated_at TEXT,
            expires_at TEXT
        )""")

init_db()

class ActivateRequest(BaseModel):
    code: str

@app.get("/health")
def health():
    return {"ok": True, "service": "RUSYA BEU"}

@app.post("/activate")
def activate(body: ActivateRequest):
    code = body.code.strip().upper()
    now = datetime.now(timezone.utc)
    with db() as con:
        row = con.execute("SELECT * FROM keys WHERE code=?", (code,)).fetchone()
        if row is None:
            raise HTTPException(404, "Код табылган жок")
        if row["expires_at"]:
            expiry = datetime.fromisoformat(row["expires_at"])
            if expiry <= now:
                raise HTTPException(410, "Коддун мөөнөтү бүткөн")
            return {"active": True, "expires_at": row["expires_at"]}
        expiry = now + timedelta(days=row["days"])
        con.execute(
            "UPDATE keys SET activated_at=?, expires_at=? WHERE code=?",
            (now.isoformat(), expiry.isoformat(), code)
        )
    return {"active": True, "expires_at": expiry.isoformat()}

class CreateKeyRequest(BaseModel):
    days: int

@app.post("/admin/create-key")
def create_key(body: CreateKeyRequest, x_admin_secret: str = Header(default="")):
    if not ADMIN_SECRET or ADMIN_SECRET == "CHANGE_THIS_BEFORE_DEPLOY" or not secrets.compare_digest(x_admin_secret, ADMIN_SECRET):
        raise HTTPException(403, "Администратор уруксаты жок")
    if body.days not in (1, 7, 30):
        raise HTTPException(400, "Мөөнөт 1, 7 же 30 күн болушу керек")
    code = "RUSYA-" + secrets.token_hex(6).upper()
    with db() as con:
        con.execute(
            "INSERT INTO keys(code, days, created_at) VALUES(?,?,?)",
            (code, body.days, datetime.now(timezone.utc).isoformat())
        )
    return {"code": code, "days": body.days}

@app.get("/admin/keys")
def list_keys(x_admin_secret: str = Header(default="")):
    if not ADMIN_SECRET or ADMIN_SECRET == "CHANGE_THIS_BEFORE_DEPLOY" or not secrets.compare_digest(x_admin_secret, ADMIN_SECRET):
        raise HTTPException(403, "Администратор уруксаты жок")
    with db() as con:
        rows = con.execute("SELECT code, days, created_at, activated_at, expires_at FROM keys ORDER BY created_at DESC LIMIT 100").fetchall()
    return [dict(row) for row in rows]
