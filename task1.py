from datetime import datetime, date

def get_days_from_today(date):

    try:
        given_date = datetime.strptime(date, "%Y-%m-%d").date()
        today = datetime.today().date()

        return (today - given_date).days
    
    except ValueError:
        raise ValueError("Date must be in format 'YYYY-MM-DD'")