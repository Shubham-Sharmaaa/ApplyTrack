from fastapi import FastAPI
from routers.applications import application_router
app = FastAPI()
app.include_router(
    application_router,
    prefix="/applications",
    tags=["Applications"])

@app.get("/health")
def health_check():
    return {"status": "healthy"}

