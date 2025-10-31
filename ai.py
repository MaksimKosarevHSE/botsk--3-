import base64
from openai import OpenAI
import json
time_available=2
interests = {"Музеи, старые места, война"}

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key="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",
)
with open('data.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

places_list = []
dg = data.get('city_places', [])
for i in range(len(dg) - 10):
    place = dg[i]
    places_list.append(f"Название: {place.get('title')}, Адрес: {place.get('address')}, Описание: {place.get('description')}")

places_str = " ".join(places_list)
def generateRoute(interests, time_available, location):
    prompt=f"""
        Ты AI-помощник туриста в Нижнем Новгороде. Пользователь предоставил следующие данные:
        
        Интересы: {interests}
        Доступное время: {time_available} часов
        Текущее местоположение: {location["display_name"]}
        Список доступных мест: {places_str}
        Создай персонализированный план прогулки по Нижнему Новгороду с учетом этих данных.
        
        Требования к ответу:
        1. Предложи 3-5 реальных мест в Нижнем Новгороде, соответствующих интересам пользователя
        2. Для каждого места объясни, почему оно подходит под интересы пользователя
        3. Предложи логичный маршрут между этими местами
        4. Создай таймлан прогулки с учетом времени на перемещение и осмотр
        5. Учитывай реальное расположение объектов и логистику перемещения
        
        Формат ответа:
        - Начни с краткого представления маршрута
        - Для каждого места: название, краткое описание, почему подходит
        - Детальный таймлан по часам
        
        Выбирай места из вышепредставленного списка мест и проверь через Яндекс карты расстояние между ними и время перемещения ПЕШКОМ
        Чтобы получать время перемещения между объектами используй Яндекс карты!
        Будь конкретен и предлагай реально существующие места из списка.
        
        Ответ в обычном текстовом формате
        """
    completion = client.chat.completions.create(
        model="tngtech/deepseek-r1t2-chimera:free",
        messages=[
            {
            "role": "user",
            "content": prompt
            }
        ]
    )
    
    return completion.choices[0].message.content
