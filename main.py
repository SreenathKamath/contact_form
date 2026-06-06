from fastapi import FastAPI,HTTPException, Depends, Request 
from sqlalchmy.orm import create_engine

from schemas import Contact
from database import get_db, Base, session_manager

app=FastAPI()

@app.post('/api/create_form')
async def createform(request:Request,Depends:Contact, db = create_engine(get_db)):
    
    data = await request.json()
    
    contact_form = Contact (name = data.name, email=data.name, text=data.text)
    db.add(contact_form)
    db.commit
    db.flush()
    