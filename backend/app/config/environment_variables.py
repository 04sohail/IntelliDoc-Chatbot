"""
Environment configuration for IntelliDoc-Chatbot backend
"""

import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# ==== Database Configuration ====
db_url = os.environ.get("DATABASE_URL")

if db_url:
    DATABASE_URL = db_url
else:
    db_user = os.environ.get("DATABASE_USER", "postgres")
    db_password = os.environ.get("DATABASE_PASSWORD", "password")
    db_name = os.environ.get("DATABASE_NAME", "intellidoc")
    db_host = os.environ.get("DB_HOST", "localhost")
    db_port = os.environ.get("DB_PORT", "5432")
    DATABASE_URL = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"

# ==== JWT & Security ====
SECRET_KEY = os.environ.get("SECRET_KEY", "your-secret-key")

# ==== SMTP Configuration ====
SMTP_API_KEY = os.environ.get("SMTP_API_KEY", "")
SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD", "")
SMTP_FROM_EMAIL = os.environ.get("SMTP_FROM_EMAIL", "")
SMTP_SERVER = os.environ.get("SMTP_SERVER", "")
SMTP_PORT = int(os.environ.get("SMTP_PORT", 587))

# ==== CORS ====
ALLOWED_ORIGINS = os.environ.get("ALLOWED_ORIGINS", "*").split(",")

# ==== Server Configuration ====
PYTHON_ENV = os.environ.get("PYTHON_ENV", "development")
HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", 4000))
PYTHON_WORKER = os.environ.get("PYTHON_WORKER", "1")

# ==== Application Metadata ====
APP_URL = os.environ.get("APP_URL", f"http://{HOST}:{PORT}")
API_URL = os.environ.get("API_URL", f"http://{HOST}:{PORT}")
BASE_DOMAIN = os.environ.get("BASE_DOMAIN", f"{HOST}:{PORT}")

# ==== Swagger Credentials ====
SWAGGER_USERNAME = os.environ.get("SWAGGER_USERNAME", "admin")
SWAGGER_PASSWORD = os.environ.get("SWAGGER_PASSWORD", "admin123")

# ==== Notifications ====
CC_EMAILS = os.environ.get("CC_EMAILS", "")
