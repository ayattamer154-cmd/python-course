months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

while True:
    date = input("Date: ").strip()
    try:
        if "/" in date:
            m, d, y = date.split("/")
            month = int(m)
            day = int(d)
            year = int(y)
            if 1 <= month <= 12 and 1 <= day <= 31:
                break
        elif "," in date:
            date = date.replace(",", "")
            m, d, y = date.split()
            day = int(d)
            year = int(y)
            if m in months:
                month = months.index(m) + 1
                if 1 <= month <= 12 and 1 <= day <= 31:
                    break
    except ValueError:
        pass

print(f"{year}-{month:02}-{day:02}")