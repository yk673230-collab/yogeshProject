
while True:
    start = int(input("Enter start number: "))
    end = int(input("Enter end number: "))

    if start > 1 and end > start:
        break
    else:
        print("Invalid! Start must be > 1 and End must be greater than Start.")

print("Prime numbers are:")


for num in range(start, end + 1):

    count = 0
    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

    if count == 2:
        print(num, end=" ")
