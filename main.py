# main.py
from fastapi import FastAPI
from routes import user_routes, publication_routes, admin_routes

app = FastAPI(title="Enterprise Social Network")

app.include_router(user_routes.router)
app.include_router(publication_routes.router)
app.include_router(admin_routes.router)

# Run with:
# uvicorn main:app --reload
