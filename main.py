# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .core.config import settings
from .database import Base, engine
from .routers import auth_routes, shop_routes, product_routes, order_routes
from .routers import admin_routes

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth_routes.router)
app.include_router(shop_routes.router)
app.include_router(product_routes.router)
app.include_router(order_routes.router)
app.include_router(admin_routes.router)


@app.get("/")
def root():
    return {"message": "Hyperlocal Marketplace API running"}
