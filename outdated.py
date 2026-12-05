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
            else:
                month = 0

            if 1 <= month <= 12 and 1 <= day <= 31:
                break

    except ValueError:
        pass

if month < 10 and day < 10:
    print(str(year) + "-0" + str(month) + "-0" + str(day))
elif month < 10:
    print(str(year) + "-0" + str(month) + "-" + str(day))
elif day < 10:
    print(str(year) + "-" + str(month) + "-0" + str(day))
else:
    print(str(year) + "-" + str(month) + "-" + str(day))