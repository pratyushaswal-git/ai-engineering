# while True:
#     try:
#         x = int(input("Enter a number x: "))
#     except ValueError:
#         print("x is not an integer")
#     else:
#         break

# print(f"x is {x}")


# def main():
#     x = get_int("Enter a number x: ")
#     print(f"x is {x}")


# def get_int():
#     while True:
#         try:
#             x = int(input("Enter a number x: "))
#         except ValueError:
#             print("X is not an integer")
#         else:
#             return x

# def get_int(prompt):
#     while True:
#         try:
#             return int(input(prompt))
#         except ValueError:
#             pass


# main()

x = 1.15*100
y = round(x, 0)
print(int(x))
print(int(y))