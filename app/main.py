# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.openapi.utils import get_openapi
# from app.core.config import settings
# from app.api.v1.endpoints.router import router as api_v1_router
# from app.middleware.auth_middleware import RateLimitMiddleware, LoggingMiddleware

# # Create FastAPI app
# app = FastAPI(
#     title=settings.APP_NAME,
#     version=settings.APP_VERSION,
#     docs_url="/docs" if settings.DEBUG else None,
#     redoc_url="/redoc" if settings.DEBUG else None,
#     openapi_url="/openapi.json" if settings.DEBUG else None
# )

# # Add CORS middleware
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # Change in production
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # Add custom middleware
# app.add_middleware(RateLimitMiddleware)
# app.add_middleware(LoggingMiddleware)

# # Include routers
# app.include_router(api_v1_router, prefix="/api")

# # Health check endpoint
# @app.get("/health")
# async def health_check():
#     return {
#         "status": "healthy",
#         "service": settings.APP_NAME,
#         "version": settings.APP_VERSION,
#         "environment": settings.ENVIRONMENT
#     }

# # Root endpoint
# @app.get("/")
# async def root():
#     return {
#         "message": f"Welcome to {settings.APP_NAME}",
#         "version": settings.APP_VERSION,
#         "docs": "/docs" if settings.DEBUG else "Not available in production"
#     }

# # Custom OpenAPI schema
# def custom_openapi():
#     if app.openapi_schema:
#         return app.openapi_schema
    
#     openapi_schema = get_openapi(
#         title=settings.APP_NAME,
#         version=settings.APP_VERSION,
#         description="Centralized Authentication Service",
#         routes=app.routes,
#     )
    
#     # Add security scheme
#     openapi_schema["components"] = openapi_schema.get("components", {})
#     openapi_schema["components"]["securitySchemes"] = {
#         "BearerAuth": {
#             "type": "http",
#             "scheme": "bearer",
#             "bearerFormat": "JWT"
#         }
#     }
    
#     # Apply security globally
#     for path in openapi_schema["paths"].values():
#         for method in path.values():
#             method["security"] = [{"BearerAuth": []}]
    
#     app.openapi_schema = openapi_schema
#     return app.openapi_schema

# app.openapi = custom_openapi

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(
#         "app.main:app",
#         host=settings.HOST,
#         port=settings.PORT,
#         reload=settings.DEBUG
#     )



from fastapi import FastAPI
from app.api.v1.endpoints.router import router as api_v1_router
from app.models.user import init_demo_users

# Initialize demo users
print("🚀 Starting Auth Service...")
init_demo_users()

app = FastAPI(
    title="Auth Service",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Include routers
app.include_router(api_v1_router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Auth Service is running", "status": "healthy"}

@app.get("/health")
async def health():
    return {"status": "healthy", "service": "Auth Service"}

print("✅ Auth Service ready!")