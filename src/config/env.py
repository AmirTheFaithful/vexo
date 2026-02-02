from os import environ
from dotenv import load_dotenv

load_dotenv()

try:
  DB_DSN: str = environ['DB_DSN']
except KeyError as exc:
  raise RuntimeError('DB_DSN variable is not set') from exc