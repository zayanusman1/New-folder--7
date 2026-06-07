def is_armstrong(num):
    num_str = str(num)
    num_digits = len(num_str)
    armstrong_sum = sum(int(digit) ** num_digits for digit in num_str)
    return armstrong_sum == num
def main():
    print("ARMSTRONG NUMBER CHECKER")
    test_numbers = [153, 370, 371, 9474, 9475]
    print("\n Testing known Armstrong numbers:")
    for number in test_numbers:
        if is_armstrong(number):
            print(f" {number} is an Armstrong number.")
        else:
            print(f" {number} is not an Armstrong number.")
        print("\n Testing user input:")
    user_input = int(input(" Enter a number to check: "))
    if is_armstrong(user_input):
        print(f" {user_input} is an Armstrong number.")
    else:
        print(f" {user_input} is not an Armstrong number.")
if __name__ == "__main__":    main()