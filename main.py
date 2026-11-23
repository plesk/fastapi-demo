import platform

import fastapi
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def read_root():
    return {
        "Hello": "World",
        "Python": platform.python_version(),
        "FastAPI": fastapi.__version__,
    }


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
