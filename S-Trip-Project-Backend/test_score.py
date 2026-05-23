import os
from dotenv import load_dotenv
load_dotenv()
from main import get_real_activities, get_smart_hotel_recommendations
from ThuatToanDeXuat import score_and_sort_activities

SERPAPI_KEY = os.environ.get('SERPAPI_KEY', '')

tours = get_real_activities('Đà Nẵng', 'Điểm tham quan')
foods = get_real_activities('Đà Nẵng', 'Quán ăn ngon')
hotels = get_smart_hotel_recommendations(SERPAPI_KEY, 'Đà Nẵng', 1000000, 3, 2, '2026-05-30', tours, foods)

print("BEFORE SCORE:", len(tours))
h, t, f = score_and_sort_activities(hotels, tours, foods, 1000000)
print("AFTER SCORE:", len(t))
print("Tours:")
for tt in t:
    print(tt['name'])
