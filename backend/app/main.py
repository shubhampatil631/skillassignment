from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.health import router as health_router
from app.config.settings import settings
from app.utils.database import connect_to_mongo, close_mongo_connection

app = FastAPI(
    title="SkillAssignment API",
    version="1.0.0",
    description="Merit-first hiring ecosystem API"
)

# CORS (development defaults)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.CORS_ORIGINS.split(',') if o.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix="/api")

@app.on_event("startup")
async def on_startup():
    await connect_to_mongo(app)

@app.on_event("shutdown")
async def on_shutdown():
    await close_mongo_connection(app)
