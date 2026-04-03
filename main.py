from module1 import get_random_digit, get_divisor_sum
from module2 import combine_digits, get_divisors
from module3 import (
    is_not_zero,
    get_divisor_count,
    get_second_largest_divisor,
    process_answer,
    process_add
)

def main():
    while True:
        a = get_random_digit()
        b = get_random_digit()
        num = combine_digits(a, b)
        if is_not_zero(num):
            break

    divisors = get_divisors(num)
    count = get_divisor_count(divisors)
    total = get_divisor_sum(divisors)
    second = get_second_largest_divisor(divisors)

    while True:
        mode = input("Add 혹은 Answer를 입력하세요 (종료: quit): ")

        if mode == "quit":
            break

        elif mode == "Answer":
            if process_answer(num, count, total, second):
                break

        elif mode == "Add":
            if process_add(num, total):
                break

        else:
            print("잘못된 입력입니다.")

if __name__ == "__main__":
    main()