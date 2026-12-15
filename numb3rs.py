import re

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    part = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
    pattern = rf"^{part}\.{part}\.{part}\.{part}$"
    return bool(re.search(pattern, ip))

if __name__ == "__main__":
    main()