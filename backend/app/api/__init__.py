from fastapi import FastAPI
from app.api import auth_router, document_router, chat_router

api_router = FastAPI()

api_router.include_router(auth_router.router)
api_router.include_router(document_router.router)
api_router.include_router(chat_router.router)
