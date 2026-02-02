from fastapi import FastAPI
from typing import AsyncIterator
from contextlib import asynccontextmanager
from asyncpg import Pool

from db.pool import create_db_pool

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
  # Dependecy injection of the db pool
  pool: Pool = await create_db_pool()
  app.state.pool = pool

  yield
  await app.state.pool.close()

app: FastAPI = FastAPI(lifespan=lifespan)
