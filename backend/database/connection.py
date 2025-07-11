from dotenv import load_dotenv
from urllib.parse import urlparse, unquote
from playhouse.pool import PooledPostgresqlDatabase
from playhouse.shortcuts import ReconnectMixin
from app.config import DATABASE_URL

load_dotenv()

class CustomPooledPostgresqlDatabase(ReconnectMixin, PooledPostgresqlDatabase):
    pass

def parse_database_url(url: str):
    parsed = urlparse(url)
    return {
        "database": parsed.path[1:],
        "user": unquote(parsed.username),
        "password": unquote(parsed.password),
        "host": parsed.hostname,
        "port": parsed.port or 5432,
    }

db_config = parse_database_url(DATABASE_URL)

# Initialize DB with pooling and reconnect support
db = CustomPooledPostgresqlDatabase(
    db_config["database"],
    user=db_config["user"],
    password=db_config["password"],
    host=db_config["host"],
    port=db_config["port"],
    max_connections=20,
    stale_timeout=300, 
)

def is_db_connected():
    """Checks if the database connection is usable."""
    try:
        with db.connection_context():
            return db.is_connection_usable()
    except Exception as e:
        print(f"[DB] Connection check failed: {e}")
        return False
