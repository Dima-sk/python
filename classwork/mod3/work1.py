import requests

def get_weather(city_name, api_key):
    url = 'https://api.openweathermap.org/data/2.5/weather'
    params = {
        "q": city,
        "units": "metric",
        "lang": "ru",
        "appid": "0d2e1d3c691a3c434b9eed37cfd952ab"
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()  # Проверка на ошибки HTTP
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Ошибка подключения: {e}")
        return None


def display_weather(data):
    if not data:
        print("Не удалось получить данные о погоде")
        return

    # Основная информация
    city = data['name']
    country = data['sys']['country']

    # Температура
    temp = data['main']['temp']
    feels_like = data['main']['feels_like']

    # Влажность
    humidity = data['main']['humidity']

    # Давление
    pressure = data['main']['pressure']
    pressure_mmhg = round(pressure * 0.750062)

    # Ветер
    wind_speed = data['wind']['speed']
    wind_deg = data['wind'].get('deg', 0)
    wind_direction = get_wind_direction(wind_deg)

    # Погодные условия
    weather_main = data['weather'][0]['main']
    weather_desc = data['weather'][0]['description']

    # Видимость
    visibility = data.get('visibility', 0) / 1000  # В км

    # Время восхода и заката
    sunrise = data['sys']['sunrise']
    sunset = data['sys']['sunset']

    # Облачность
    clouds = data['clouds']['all']

    # Вывод информации
    print(f"ПОГОДА В ГОРОДЕ: {city}, {country}")
    print(f"Температура: {temp}°C")
    print(f"Ощущается как: {feels_like}°C")
    print(f"Ветер: {wind_speed} м/с, направление: {wind_direction}")
    print(f"Давление: {pressure} гПа ({pressure_mmhg} мм рт.ст.)")
    print(f"Влажность: {humidity}%")
    print(f"Погода: {weather_main} - {weather_desc}")
    print(f"Видимость: {visibility} км")
    print(f"Облачность: {clouds}%")
    print(f"Восход: {format_time(sunrise)}")
    print(f"Закат: {format_time(sunset)}")
    print("=" * 50)

def get_wind_direction(degrees):
    directions = ['С', 'СВ', 'В', 'ЮВ', 'Ю', 'ЮЗ', 'З', 'СЗ']
    index = round(degrees / 45) % 8
    return directions[index]

def format_time(timestamp):
    from datetime import datetime
    return datetime.fromtimestamp(timestamp).strftime('%H:%M:%S')

if __name__ == "__main__":
    # API ключ OpenWeatherMap
    API_KEY = "0d2e1d3c691a3c434b9eed37cfd952ab"

    # Проверка наличия API ключа
    if API_KEY != "0d2e1d3c691a3c434b9eed37cfd952ab":
        print("ВНИМАНИЕ: Вам нужно получить API ключ!")
        print("1. Зарегистрируйтесь на https://openweathermap.org/")
        print("2. Получите бесплатный API ключ в разделе 'API Keys'")
        print("3. Вставьте ключ в переменную API_KEY в коде")
        print("\nИли введите ваш ключ сейчас:")
        API_KEY = input("API Key: ").strip()

    # Ввод названия города
    city = input("\nВведите название города: ").strip()

    if city:
        # Получение данных о погоде
        weather_data = get_weather(city, API_KEY)

        # Отображение результатов
        display_weather(weather_data)
    else:
        print("Название города не введено!")