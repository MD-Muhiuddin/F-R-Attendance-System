from fastapi import FastAPI
from app.core.database import engine, Base
from app.api.api_routers import api_router

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Face Recognition Attendance System",
    version="1.0.0"
)
app.include_router(api_router, prefix="/api/v1")

@app.get("/",tags=["Root"])
async def root(): return {"message": "FR  AI Memory Online"}