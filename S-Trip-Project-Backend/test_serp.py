import os
from dotenv import load_dotenv
load_dotenv()
from main import get_real_activities

res = get_real_activities('Đà Nẵng', 'Điểm tham quan')
for r in res:
    print(f"{r['name']}: {r['lat']}, {r['lng']}")
