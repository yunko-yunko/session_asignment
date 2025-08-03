from fastapi import FastAPI
from app.database import engine
from app import model
from app.domain.user import user_router
from starlette.middleware.sessions import SessionMiddleware

model.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user_router.router)
app.add_middleware(SessionMiddleware, secret_key="your_secret_key")
