import re
from datetime import datetime

def clean_finding(text):
    return re.sub(r'\x1b\[[0-9;]*m', '', str(text)).strip()

def parse_testssl_data(raw_data):
    report = {
        "vulnerabilities": [],
        "overall_grade": "N/A",
        "target_url": "Unknown",
        "scan_date": datetime.now().isoformat()  # ADD THIS: Gives Pydantic the date it wants
    }

    for entry in raw_data:
        if not isinstance(entry, dict):
            continue
            
        if entry.get("id") == "service": # Usually one of the first entries
            report["target_url"] = entry.get("ip", "Unknown")

        if entry.get("id") == "overall_grade":
            report["overall_grade"] = clean_finding(entry.get("finding", "N/A"))
        
        if entry.get("severity") in ["HIGH", "CRITICAL"]:
            report["vulnerabilities"].append({
                "id": entry.get("id"),
                "severity": entry.get("severity"),
                "finding": clean_finding(entry.get("finding", ""))
            })
    
    return report