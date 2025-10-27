from fastapi import FastAPI

# Routers
from app.api.routes.public import health

#main app
app = FastAPI(title="FastAPI + GitLab SSO Demo", version="1.0.0")
@app.get("/", tags=["root"])

#Root route 
def root():
    return {
        "message": "Welcome to the FastAPI + GitLab SSO Demo",
        "docs": "/docs",
        "public_routes": ["/health", "/login"],
        "secure_routes": ["/me", "/books"],
    }

app.include_router(health.router)
