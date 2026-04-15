from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parents[1]
API_PATH = BASE_DIR / "data" / "api_live.json"

def read_api_json():
    with open(API_PATH, "r", encoding="utf-8") as f:
        return json.load(f)
