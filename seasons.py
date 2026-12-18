from datetime import date
import inflect

def main():
    birth_str = input("Date of Birth (YYYY-MM-DD): ").strip()
    try:
        birth_date = parse_date(birth_str)
    except ValueError as e:
        print(f"Invalid date: {e}")
        return

    today = date.today()
    if birth_date > today:
        print("Birth date is in the future")
        return

    minutes = minutes_since_birth(birth_date, today)
    p = inflect.engine()
    words = p.number_to_words(minutes, andword="").capitalize()
    print(f"{words} minutes")

def parse_date(value: str) -> date:
    parts = value.split("-")
    if len(parts) != 3:
        raise ValueError("Invalid date format. Use YYYY-MM-DD.")

    year, month, day = parts
    if not (len(year) == 4 and len(month) == 2 and len(day) == 2):
        raise ValueError("Invalid date format. Use YYYY-MM-DD.")

    try:
        return date(int(year), int(month), int(day))
    except ValueError:
        raise ValueError("Invalid date")


def minutes_since_birth(birth_date: date, today: date) -> int:
    days = (today - birth_date).days
    return days * 24 * 60

if __name__ == "__main__":
    main()