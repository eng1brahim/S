from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from urllib.parse import urlparse, parse_qs
import os, math, tempfile ,signal, subprocess,uuid
from app.ClassVideo.video_utils import VideoUtils

from app.routes.info import router as info_router

from app.routes.download import router as download_router
from app.routes.history import router as history_router
from app.routes.merge import router as merge_router
#
app = FastAPI(title="Video API Backend 🚀")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    
)

app.include_router(info_router, prefix="/api")
# app.include_router(download_router, prefix="/api")
# app.include_router(history_router, prefix="/api")
# app.include_router(merge_router, prefix="/api")
# 
@app.get("/")
def home():
    return {"message": "Backend Running Successfully 🎯"}