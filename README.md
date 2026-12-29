# bike-rental — велосипед жалдау жобасы

Оқу жобасы: `Bike` класы велосипедтің нөмірін, бекетін және жалдау
уақытын (минутпен) сақтайды, ал `config.py` ең аз жалдау құнын
(`MIN_PRICE`) анықтайды.

## Құрылым
- `models.py` — `Bike(number, station, minutes)` класы: `__init__`, `__str__`, `price()`;
- `config.py` — `MIN_PRICE` тұрақтысы;
- `.gitignore` — `__pycache__/`, `.env`, `*.log`.

## Мысал
```python
from models import Bike

bike = Bike("A-101", "Орталық саябақ", 45)
print(bike)          # Bike(A-101, Орталық саябақ, 45 мин)
print(bike.price())  # 90
```
