import requests
from typing import Dict, Any

def get_rate() -> float:
    try:
        res = requests.get("https://open.er-api.com/v6/latest/USD", timeout=5)
        res.raise_for_status()
        data: Dict[str, Any] = res.json()
        return data["rates"].get("VND", 0.0)
    except Exception as e:
        print(f" Lỗi: {e}")
        return 0.0

if __name__ == "__main__":
    vnd = get_rate()
    if vnd: print(f" Tỷ giá hôm nay: 1 USD = {vnd:,} VND")