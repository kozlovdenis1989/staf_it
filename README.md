# Инструкция по запуску
1. Создать виртуальную среду: `python -m venv venv`
2. Активировать:
   - Windows: `.\venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
3. Установить зависимости: `pip install -r requirements.txt`

## Запуск отчета
python main.py --files economic1.csv economic2.csv --report average-gdp

## Запуск тестов
pytest --cov=main