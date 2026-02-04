from fastapi import FastAPI
from app.api.routes.simulate import router as simulate_router
from app.core.config import settings

app = FastAPI(title=settings.APP_NAME)

app.include_router(simulate_router, prefix="/simulate", tags=["Simulation"])


@app.get("/")
def read_root():
    return {"message": "Welcome to FastBox Mystery Delivery System!"}
