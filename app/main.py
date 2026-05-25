from fastapi import FastAPI

from app.api.bot_webhook import router as bot_router


app = FastAPI()

app.include_router(bot_router)
