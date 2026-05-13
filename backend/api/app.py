from fastapi import FastAPI

from backend.api.routes import router

from backend.database.db import (
    Base,
    engine,
)

from backend.database import models

app = FastAPI(
    title="RenewOpt API",
    version="0.1.0"
)
Base.metadata.create_all(bind=engine)

app.include_router(router)
