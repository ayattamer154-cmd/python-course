def shorten(word):
    result = ""
    i = 0
    while i < len(word):
        char = word[i]

        if char not in "aeiouAEIOU":
            result += char
        i += 1
    return result
def main():
    text = input("Enter text: ").strip()
    print(shorten(text))


if __name__ == "__main__":
    main()