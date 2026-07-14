from fastapi import FastAPI
from api.gmail_routes import router as gmail_router
from api.auth_routes import router as auth_router
from config import settings
from database import Base, engine
from api.agent_routes import router as agent_router
from api.search_routes import router as search_router
from api.thread_routes import router as thread_router
from api.draft_routes import router as draft_router
from api.send_routes import router as send_router
from api.contact_routes import router as contact_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Personal Mail Agent",
    version="1.0.0",
)

app.include_router(auth_router)
app.include_router(gmail_router)
app.include_router(agent_router)
app.include_router(search_router)
app.include_router(thread_router)
app.include_router(draft_router)
app.include_router(send_router)
app.include_router(contact_router)


@app.get("/")
def root():
    return {
        "status": "running",
        "project": "Personal Mail Agent",
        "host": settings.HOST,
    }