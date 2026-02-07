from datetime import datetime
from application.salary import *
from application.db.people import *


if __name__ == "__main__":
    print(f"Запуск из dirty_main.py Дата:{datetime.now()}")
    calculate_salary()
    get_employees()
    