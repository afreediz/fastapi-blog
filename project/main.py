from logs_setup import setup_logging
setup_logging()

import uvicorn
from fastapi import FastAPI
import logging

from routers.user import user_router
from routers.blog import blog_router

app = FastAPI(
        swagger_ui_parameters={
        "syntaxHighlight.theme": "monokai",
        "layout": "BaseLayout",
        "filter": True,
        "tryItOutEnabled": True,
        "onComplete": "Ok"
    },
)

app.include_router(user_router)
app.include_router(blog_router)

@app.on_event("startup")
async def setup_logging_event():
    logger = logging.getLogger("main")
    logger.info("Server started (startup event)")

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)