import requests
from typing import Dict, Any

def get_weather(city: str) -> None:
    try:
        res = requests.get(f"https://wttr.in/{city}?format=j1", timeout=5)
        res.raise_for_status()
        data: Dict[str, Any] = res.json()["current_condition"][0]
        
        print(f" Thời tiết {city.upper()}:")
        print(f"- Nhiệt độ: {data['temp_C']}°C")
        print(f"- Độ ẩm: {data['humidity']}%")
    except Exception as e:
        print(f" Lỗi: {e}")

if __name__ == "__main__":
    get_weather("Saigon")