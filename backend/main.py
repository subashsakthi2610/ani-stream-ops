"""Backend entry point"""
import uvicorn
import os
from app.main import create_app
from app.config import get_settings


if __name__ == "__main__":
    settings = get_settings()
    
    uvicorn.run(
        "app.main:create_app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        factory=True,
    )
