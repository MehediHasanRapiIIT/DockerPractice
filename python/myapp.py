# user_name = input("Enter your name: ")
# if user_name:
#     with open("user_info.txt", "a") as file:
#         file.write(user_name+ "\n")

# show_info = input("Would you like to see all user names? (y/n): ")
# if show_info == 'y':
#     try:
#         with open("user_info.txt", "r") as file:
#             content = file.readlines()
#     except Exception as e:
#         print(e, type(e))
#     else:
#         for line in content:
#             print(f'{line.rstrip()}')

try:
    with open("servers.txt", "r") as file:
        content = file.readlines()
except Exception as e:
    print(e, type(e))
else:
    for line in content:
        print(f'{line.rstrip()}')


