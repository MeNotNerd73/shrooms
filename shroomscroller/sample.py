def numbers():
    for n in range(1, 6):
        yield n

gen = numbers()

while True:
    command = input("Press Enter for next value, or type 'q' to quit: ")

    if command == "q":
        break

    try:
        print(next(gen))
    except StopIteration:
        print("No more values!")
        break