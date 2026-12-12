def main():
    while True:
        try:
            fraction = input("Fraction: ")
            x, y = fraction.split("/")
            num1 = int(x)
            num2 = int(y)
            if num1 < 0 or num2 <= 0 or num1 > num2:
                continue
            result = fill(num1, num2)
            if result in ("F", "E"):
                print(result)
            else:
                print(f"{result}%")
            break
        except (ValueError, ZeroDivisionError):
            pass
def fill(num1, num2):
    ratio = num1 / num2
    if ratio >= 0.99:
        return "F"
    elif ratio <= 0.01:
        return "E"
    else:
        return round(ratio * 100)
if __name__ == "__main__":
    main()