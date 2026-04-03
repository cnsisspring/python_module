def combine_digits(a, b):
    return a * 10 + b

def get_divisors(num):
    divisors = []
    for i in range(1, num + 1):
        if num % i == 0:
            divisors.append(i)
    return divisors

def print_answer_info(count, total, second):
    print(count)
    print(total)
    print(second)