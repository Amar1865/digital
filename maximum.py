n = int(input("enter n value:"))
students = []

for _ in range(n):
    name = input("enter name:")
    score = float(input("enter marks:").strip())
    students.append([name, score])

scores = sorted(set(s[1] for s in students))
second_lowest = scores[1]

result = []
for s in students:
    if s[1] == second_lowest:
        result.append(s[0])

result.sort()

for name in result:
    print(name)