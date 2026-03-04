start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
squares = []
even_squares = []
odd_squares = []
for num in range(start, end + 1):
    square = num * num
    squares.append(square)
    if square % 2 == 0:
        even_squares.append(square)
    else:
        odd_squares.append(square)
print("All Square Values:", squares)
print("Even Square Values:", even_squares)
print("Odd Square Values:", odd_squares)