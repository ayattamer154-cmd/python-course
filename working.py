import re

def main():
    print(convert(input("Hours: ")))

def convert(s):
    match = re.fullmatch(r"(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)", s)

    if not match:
        raise ValueError
    h1, m1, p1, h2, m2, p2 = match.groups()
    h1 = int(h1)
    h2 = int(h2)
    m1 = int(m1 or 0)
    m2 = int(m2 or 0)
    if h1 < 1 or h1 > 12 or h2 < 1 or h2 > 12:
        raise ValueError
    if m1 > 59 or m2 > 59:
        raise ValueError
    if p1 == "PM" and h1 != 12:
        h1 += 12
    elif p1 == "AM" and h1 == 12:
        h1 = 0
    if p2 == "PM" and h2 != 12:
        h2 += 12
    elif p2 == "AM" and h2 == 12:
        h2 = 0
    return f"{h1:02}:{m1:02} to {h2:02}:{m2:02}"
if __name__ == "__main__":
    main()