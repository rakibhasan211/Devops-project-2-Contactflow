from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()

# ---------- CORS CONFIG ----------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ---------------------------------

# ---------- DATABASE CONFIG ----------
DB_HOST = "127.0.0.1"
DB_NAME = "contactflow"
DB_USER = "postgres"
DB_PASSWORD = "rakib2005"
DB_PORT = "5432"
# ------------------------------------

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )

# ---------- DATA MODEL ----------
class Contact(BaseModel):
    name: str
    phone: str
    email: str
# -------------------------------

# ---------- API ENDPOINTS ----------
@app.get("/")
def root():
    return {"message": "ContactFlow API is running"}

@app.post("/contacts")
def create_contact(contact: Contact):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "INSERT INTO contacts (name, phone, email) VALUES (%s, %s, %s) RETURNING *;",
        (contact.name, contact.phone, contact.email)
    )
    row = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return row

@app.get("/contacts")
def get_contacts():
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM contacts ORDER BY id;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

@app.get("/contacts/{id}")
def get_contact(id: int):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM contacts WHERE id=%s;", (id,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Contact not found")
    return row

@app.delete("/contacts/{id}")
def delete_contact(id: int):
    conn = get_connecti_

