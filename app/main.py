from fastapi import FastAPI
from app.api.routes.student import router as student_router

app = FastAPI()

app.include_router(student_router)


@app.get("/")
async def root():
    return {"message": "FastAPI is running"}