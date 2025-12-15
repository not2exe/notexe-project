from contextlib import asynccontextmanager
from fastapi import FastAPI

from todo_app.configuration.database_configuration import init_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(title="TODO Service", version="1.0.0", lifespan=lifespan)

