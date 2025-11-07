from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import auth, scan, news

app = FastAPI(title="SonarCurv Threat Intelligence API")

# Allow frontend (React) to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in production restrict to ["http://localhost:5173"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(scan.router, prefix="/scan", tags=["IOC Scan"])
app.include_router(news.router, prefix="/news", tags=["News"])

@app.get("/")
def root():
    return {"message": "SonarCurv Threat Intelligence API is running 🚀"}
