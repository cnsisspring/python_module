import random

def get_random_digit():
    return random.randint(0, 9)

def get_divisor_sum(divisors):
    return sum(divisors)

def check_guess_loop(num):
    while True:
        user = input()
        if user == "quit":
            return True
        guess = int(user)
        if guess == num:
            print("true")
            return True
        else:
            print("false")
            if guess < num:
                print("up")
            else:
                print("down")