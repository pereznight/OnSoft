import requests

def get_weather(city_name, api_key):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric&lang=pt"
    response = requests.get(url)


    # Exibindo o status code e a resposta do API para diagnostico

    print("Codigo de Status:", response.status_code)
    print("Resposta da API:", response.text)

    if response.status_code == 200:
        data = response.json()
        city = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        weather_desc = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]

        print(f"previsão do tempo para {city}, {country}:")
        print(f"temperatura: {temp}°C")
        print(f"condição: {weather_desc.capitalize()}")
        print(f"unidade: {humidity}%")
        print(f"velocidade do vento: {wind_speed} m/s")
    else:
        print("Erro ao obter dados. Verifique o nome da cidade e tente novamente")
if __name__ == "__main__":
    API_KEY = "3f56a6c3b9a9503f395c5c44955aaa37"
    cidade = input("Digite o nome da cidade: ")
    get_weather(cidade, API_KEY)