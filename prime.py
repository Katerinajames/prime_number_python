
number = int(input("Enter a number\n"))

# Negative numbers, 0 and 1 are not primes
if number > 1:
    # Iterate from 2 to number // 2
    for i in range(2, (number // 2) + 1):
        # If number is divisible by any number between
        # 2 and number / 2, it is not prime
        if number % i == 0:
            print(number, "is not a prime number")
            break
    else:
        print(number, "is a prime number")
else:
    print(number, "is not a prime number")
