from contextlib import asynccontextmanager
from fastapi import FastAPI

from shorturl_app.configuration.database_configuration import init_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(title="Short URL Service", version="1.0.0", lifespan=lifespan)