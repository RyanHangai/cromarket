def main():
    print("Welcome to cromarket")

    print("Chosse a option:")
    print("[0] -> Exit\n[1] -> Crate account\n[2] -> Login")
    escolha_usuario = int(input())

    match escolha_usuario:
        case 0:
            print("See you next time")
        case 1:
            print("Create account")
            create_user()
        case 2:
            print("Access in your account")
            login_user()


def create_user():
    name = input("Your Username: ")
    email = input("Your Email: ")
    password = input("Your password: ")

    with open("Users.txt", "a", encoding="utf-8") as txt:
        txt.write(f"{name},{email},{password}\n")

    print("User created was successfuly")


def login_user():
    name = input("Your Username: ")
    email = input("Your Email: ")
    password = input("Your password: ")

    with open("Users.txt", "r", encoding="utf-8") as login:
        # if name == login.readline(1):
        #     print(f"acertou {line}")
        for line in login:
            user_data = line.strip("\n").split(",")
            if len(user_data) < 3:
                continue
            else:
                if name == user_data[0] and email == user_data[1] and password == user_data[2]:
                    print("Login successful")
                    return

    print("Invalid username or password")




if __name__ == "__main__":
    main()
