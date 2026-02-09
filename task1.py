from datetime import datetime


def get_days_from_today(date_str: str) -> int:

    try:
        given_date = datetime.strptime(date_str, "%Y-%m-%d").date()  # Перетворення рядку у дату
        today = datetime.today().date()  # Отримання поточної дати
        return (today - given_date).days  # Різниця між датами
    
    except ValueError: # Якщо формат дати неправильний
        raise ValueError("Date must be in format 'YYYY-MM-DD'")

    
if __name__ == "__main__":
    print(get_days_from_today("2026-01-08"))