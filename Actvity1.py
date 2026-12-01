grades = {"Manan": 88, "Vansh": 95, "Shiven": 76, "Dev": 92, "Amit": 81}

total = 0
for score in grades.values():
    total += score

average = total / len(grades)
print("Class average: ", average)

top_name = ""
top_score = 0

for name, score in grades.items():
    if score > top_score:
        top_score = score
        top_name = name

print("Top Scorer: ", top_name, "with", top_score)

lookup_name = input("Enter a student name: ")
result = grades.get(lookup_name, "Not found")
print("Score:", result)