print("Mirrored right-angled triangle pattern using asterisks (*):")
n = int(input("Enter the number of rows: "))

# Left triangle (right-aligned)
for i in range(n):
    for j in range(n - i - 1):
        print(" ", end="")
    for j in range(i + 1):
        print("*", end="")
    print()