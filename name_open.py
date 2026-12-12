info = []
with open("name.inf") as file:
    for line in file:
        name, age = line.rstrip().split(",")
        ppl = {"name": name, "age": age}
        info.append(ppl)
for person in sorted(info, key=lambda ppl : ppl["age"]):
    print(f"{person['name']} is {person['age']}")