
user_input = input("Enter numbers separated by spaces: ")

num_list = list(map(int, user_input.split()))

positives = [num for num in num_list if num > 0]

print("Output:", positives)
