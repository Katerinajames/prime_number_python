
---

# prime_number.py

A Python program that checks whether a number is a prime number.

### How It Works

Negative numbers, 0, and 1 are not prime. For numbers greater than 1, the program tries every divisor from 2 to `number // 2`. If it finds a divisor with `number % i == 0`, it prints that the number is not prime and stops with `break`. If the loop finishes without a `break`, the `else` of the `for` runs and prints that the number is prime.

### Features

- User input converted with `int(input(...))`
- Loop with `for` and `range()`
- Modulo operator `%` to find divisors
- `for / else` with `break`

### How to Run

```bash
python prime_number.py
```

### Example

```
Enter a number
9
9 is not a prime number
```

```
Enter a number
7
7 is a prime number
```
