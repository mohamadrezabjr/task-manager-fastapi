from fastapi import FastAPI
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Start Application")
    yield
    print("Stop Application")

app = FastAPI(title="TaskManager" ,description="An API for task manger like Trello but simpler.", lifespan=lifespan)