from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import auth, compress, ai, dashboard

app = FastAPI(title="AI DataTree Compressor")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth")
app.include_router(compress.router, prefix="/api/compress")
app.include_router(ai.router, prefix="/api/ai")
app.include_router(dashboard.router, prefix="/api/dashboard")