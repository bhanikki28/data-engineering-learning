import csv

# Open your file
with open("expenses.csv", "r") as file:
    # Read the file using your pipe delimiter
    reader = csv.reader(file, delimiter="|")

    # Skip the header row
    next(reader)

    # Print or process the remaining data rows
    for row in reader:
        # row is a list, e.g., ['2026-11-01 ', ' food ', ' 20']
        print(" | ".join([item.strip() for item in row]))


## Write and Read through file 
# 1. Read the original file and write the filtered data to a new file
with (
    open("expenses.csv", "r") as infile,
    open("notes.txt", "w", newline="") as outfile,
):
    reader = csv.reader(infile, delimiter="|")
    writer = csv.writer(outfile, delimiter="|")

    # Skip the header row
    next(reader)

    # Write the remaining rows cleanly to the new file
    for row in reader:
        cleaned_row = [item.strip() for item in row]
        writer.writerow(cleaned_row)

# 2. Read the new file line by line with an index starting from 1
with open("notes.txt", "r") as new_file:
    # start=1 tells enumerate to begin counting at 1 instead of 0
    for index, line in enumerate(new_file, start=1):
        print(f"{index}: {line.strip()}")


## Exercise 3
with open("expenses.csv", "r") as f:
    reader = csv.DictReader(f)
    total = 0
    for row in reader:
        amount = float(row["amount"])
        print(f"{row['date']} | {row['category']} | {amount}")
        total += amount
    print(f"The total amount is {total:.2f}")


## Exercise 4
with open("expenses.csv", "r") as f:
    reader = csv.DictReader(f)
    totals = {}
    count = {}
    for row in reader:
        amount = float(row["amount"])
        category = row["category"]
        if category in count:
            count[category] += 1
            totals[category] += amount
        else:
            count[category] = 1
            totals[category] = amount
        
print(count, totals)