from module1 import get_divisor_sum, check_guess_loop
from module2 import print_answer_info

def is_not_zero(num):
    return num != 0

def get_divisor_count(divisors):
    return len(divisors)

def get_second_largest_divisor(divisors):
    return sorted(divisors)[-2]

def process_answer(num, count, total, second):
    print_answer_info(count, total, second)
    return check_guess_loop(num)

def process_add(num, divisor_sum):
    print(num)
    while True:
        user = input()
        if user == "quit":
            return True
        val = int(user)
        if val == divisor_sum:
            print("true")
            return True
        else:
            print("false")
            if val < divisor_sum:
                print("up")
            else:
                print("down")