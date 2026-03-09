from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient # Correct
from fastapi import FastAPI, UploadFile, File
from beanie import init_beanie
from .models import ScanReport  # Added the dot (.)
import json
from .parser_service import parse_testssl_data  # Added the dot (.)

from contextlib import asynccontextmanager
@asynccontextmanager

async def lifespan(app: FastAPI):
    # --- Startup Logic ---
    mongodb_uri="mongodb+srv://indianhearts2:nPyVjVT75GksPxpL@cluster0.irkzr2r.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
    client = AsyncIOMotorClient(mongodb_uri)
    await init_beanie(database=client.crypto_inventory, document_models=[ScanReport])
    
    yield  # The app runs while this stays open
    
    # --- Shutdown Logic (Optional) ---
    client.close()

app = FastAPI(lifespan=lifespan)

@app.get("/api/scans")
async def get_scans():
    results = await ScanReport.find_all().to_list()
    print(f"DEBUG: Found {len(results)} scans in database")
    return results

@app.post("/api/upload")
async def upload_scan(file: UploadFile = File(...)):
    content = await file.read()
    
    if not content:
        return {"error": "File is empty"}

    try:
        # Decode bytes to string and strip whitespace before loading
        decoded_content = content.decode("utf-8").strip()
        raw_data = json.loads(decoded_content)
    except json.JSONDecodeError as e:
        return {"error": f"Invalid JSON format: {str(e)}"}
    
    cleaned_data = parse_testssl_data(raw_data)
    new_report = ScanReport(**cleaned_data)
    await new_report.insert()
    
    return {"status": "success", "id": str(new_report.id)}