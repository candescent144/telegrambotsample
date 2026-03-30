import requests
from config.settings import WEATHER_API_KEY

def get_weather(city: str) -> str:
    if not WEATHER_API_KEY:
        return "❌ API ключ не настроен"
    
    url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': WEATHER_API_KEY,
        'units': 'metric',
        'lang': 'ru'
    }
    
    try:
        resp = requests.get(url, params=params, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            return (f"🌤️ *Погода в {city}*\n"
                    f"🌡️ {data['main']['temp']:.0f}°C\n"
                    f"💧 Влажность: {data['main']['humidity']}%\n"
                    f"💨 Ветер: {data['wind']['speed']} м/с")
        return f"❌ Город '{city}' не найден"
    except:
        return "❌ Ошибка подключения"