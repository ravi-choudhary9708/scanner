from beanie import Document
from pydantic import BaseModel
from typing import List, Optional

class CryptoFinding(BaseModel):
    id: str
    severity: str
    finding: str

class ScanReport(Document):
    target_url: str
    scan_date: str
    overall_grade: str
    vulnerabilities: List[CryptoFinding]

    class Settings:
        name = "scans"