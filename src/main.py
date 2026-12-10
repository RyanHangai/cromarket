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
        txt.write(f"{name}\n")
        txt.write(f"{email}\n")
        txt.write(f"{password}\n")
        txt.write("-------------------------\n")

    print("User created was successfuly")


def login_user():
    name = input("Your Username: ")
    password = input("Your password: ")

    with open("Users.txt", "r", encoding="utf-8") as login:
        if name == login.readline(1):
            print(f"acertou {line}")



if __name__ == "__main__":
    main()
