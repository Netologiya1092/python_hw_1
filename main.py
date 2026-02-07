from datetime import datetime
from application.salary import calculate_salary
from application.db.people import get_employees



def main():
    print(f"Текущая дата: {datetime.now().strftime('%d-%m-%Y')}")
    print("_" * 20 )



    calculate_salary()
    get_employees()

if __name__ == "__main__":
    main()
    
 