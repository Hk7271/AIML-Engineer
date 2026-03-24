import os
from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import uvicorn
from agno.agent import Agent
from agno.models.groq import Groq
from agno.db.postgres import PostgresDb
from database import SessionLocal, UIEntry, init_db

load_dotenv()


DB_URL = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@127.0.0.1:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"


app = FastAPI()

@app.on_event("startup")
def startup_event():
    try:
        init_db()
        print(" Business Database (ui_entries) connected.")
    except Exception as e:
        print(f" DATABASE ERROR: {e}")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


groq_model = Groq(id="llama-3.3-70b-versatile")

try:
   
    agent_db = PostgresDb(db_url=DB_URL, table="agent_sessions", schema="ai")
except TypeError:
    try:
        
        agent_db = PostgresDb(db_url=DB_URL, table_name="agent_sessions", schema="ai")
    except TypeError:
        
        agent_db = PostgresDb(DB_URL)


agent = Agent(
    model=groq_model,
    db=agent_db,
    description="Finance Sync Agent: Managing UI data and Session history via Groq."
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/sync-data")
async def sync_data(payload: dict, db: Session = Depends(get_db)):
    user_text = payload.get("text")
    if_status = payload.get("status", False)

    if not user_text or not if_status:
        return {"message": "Invalid input or status False"}

    existing = db.query(UIEntry).filter(UIEntry.user_input == user_text).first()
    
    if existing:
        return {"source": "PostgreSQL DB", "response": f"Entry exists: {user_text}"}

    try:
        new_record = UIEntry(user_input=user_text, if_status=True)
        db.add(new_record)
        db.commit()
        
      
        agent_response = agent.run(f"User added: {user_text}. Briefly acknowledge.")
            
        return {
            "source": "PostgreSQL DB (New)", 
            "agent_msg": agent_response.content,
            "message": "Data synced."
        }
    except Exception as e:
        db.rollback()
        return {"error": f"Sync Failed: {str(e)}"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)