from fastapi import FastAPI
from auth_routes import router as auth_router
from products import router as products_router

app = FastAPI()
app.include_router(auth_router)
app.include_router(products_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)