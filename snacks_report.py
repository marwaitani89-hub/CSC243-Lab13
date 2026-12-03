
rows = []
sold = {}
kinds = {}
count = 0

try:
    with open("snacks.txt") as file:

        for line in file:
            line = line.strip()
            fields = line.split(",")

            name = fields[0]
            snack = fields[1]

            try:
                amount = int(fields[2])
            except ValueError:
                continue

            rows.append([name, snack, amount])

            sold[name] = amount

            if snack not in kinds:
                kinds[snack] = []

            kinds[snack].append(name)

            count += 1

    print(count)
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds["chips"]))

    with open("big.txt", "w") as file:

        for row in rows:
            if row[2] >= 3:
                file.write(row[0] + "\n")

except FileNotFoundError:
    print("File not found.")
