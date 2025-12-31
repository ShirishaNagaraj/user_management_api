from fastapi import FastAPI
# FastAPI → main class used to create the web application

from database.session import lifespan
# lifespan → async context manager used to handle startup & shutdown events
# (e.g., create database tables when app starts)

from routers.user_router import router as user_router
# Import user API routes and rename for clarity

from routers.holiday_router import router as holiday_router

app = FastAPI(
    title="Enterprise User Management/Swagger",lifespan=lifespan,docs_url="/enterprise-user-management/swagger", swagger_ui_parameters={
        "defaultModelsExpandDepth": -1,"tryItOutEnabled": True})
    # Title shown in Swagger UI
    # Runs startup and shutdown logic (DB connection, table creation)
    # Custom URL for Swagger documentation
    # Hides schema models by default in Swagger UI
    # Allows "Try it out" feature in Swagger
    

# Creates the FastAPI application instance

@app.get("/", tags=["Root"])
# Defines a GET API at root URL

async def root():
    # Async function to handle root request
    return {"message": "Hello World"}
    # Simple response to verify API is running

app.include_router(user_router)
# Attaches all user-related APIs to the main app

app.include_router(holiday_router)

