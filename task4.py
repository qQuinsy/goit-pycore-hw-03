from datetime import datetime, date, timedelta


def get_upcoming_birthdays(users):  # поточна дата
    today = datetime.today().date()
    end_date = today + timedelta(days=7)
    upcoming_birthdays = []

    for user in users:  # проходимо по всіх користувачах
       
        bday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()

        bday_this_year = date(today.year, bday.month, bday.day)

        if bday_this_year < today: # якщо день народження вже був — беремо наступний рік
            bday_this_year = date(today.year + 1, bday.month, bday.day)

        if today <= bday_this_year <= end_date: # перевіряємо, чи день народження в межах 7 днів
            congratulation_date = bday_this_year

            if congratulation_date.weekday() == 5:
                congratulation_date += timedelta(days=2)

            elif congratulation_date.weekday() == 6:
                congratulation_date += timedelta(days=1)
                upcoming_birthdays.append({  # додаємо користувача до списку привітань
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })

    return upcoming_birthdays


if __name__ == "__main__":
    
    users = [
    {"name": "John Doe", "birthday": "1985.02.08"},
    {"name": "Jane Smith", "birthday": "1990.02.10"}
]
    
    upcoming_birthdays = get_upcoming_birthdays(users)
    print("Список привітань на цьому тижні:", upcoming_birthdays)