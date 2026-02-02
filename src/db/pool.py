from asyncpg import Pool, create_pool
from fastapi import Request

from config.env import DB_DSN

async def create_db_pool() -> Pool:
  '''
  Creates and returns a new database connection pool.

  The pool is intended to be created once during application startup
  and reused for the entire lifetime of the process.

  Raises:
    asyncpg.PostgresError: If the connection cannot be established.
  '''
  return await create_pool(dsn=DB_DSN)

async def get_db_pool(request: Request) -> Pool:
  '''
  Provide access to the application-wide database connection pool.
  
  The pool is created during application startup and stored on
  `app.state`. This dependency does not create or manage the pool
  lifecycle and must only be used after app initialization.
  '''
  return request.app.state.pool