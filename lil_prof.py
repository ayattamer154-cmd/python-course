import random

ops = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a // b,
}

levels = {
    "easy": 9,
    "average": 100,
    "hard": 1000,
}

lev = input("enter exam level (easy-average-hard) : ").lower().strip()

if lev in levels:
    max_num = levels[lev]
    score = 0
    i = 0

    while i < 10:
        ope = random.choice(list(ops.keys()))
        num1 = random.randint(0, max_num)
        num2 = random.randint(1, max_num) if ope == "/" else random.randint(0, max_num)
        result = ops[ope](num1, num2)

        k = 0
        while k < 3:
            try:
                ans = int(input(f"enter your answer to : {num1} {ope} {num2} "))
            except ValueError:
                print("please enter a valid number!")
                k = k + 1
                continue

            if ans == result:
                print("correct!")
                score = score + 1
                break
            else:
                print("try again !")
            k = k + 1

        i = i + 1

    print(f"Your score: {score} / 10")
else:
    print("not valid!")