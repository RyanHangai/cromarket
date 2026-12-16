def main():
    print("Welcome to cromarket")

    print("Chosse a option:")

    while True:
        print("[0] -> Exit\n[1] -> Crate account\n[2] -> Login")
        user_choice = int(input())
        match user_choice:
            case 0:
                print("See you next time")
                break
            case 1:
                print("Create account")
                create_user()
            case 2:
                print("Access in your account")
                if login_user() == True:
                    menu_principal()
            case _:
                print("Choose a valid option")


def create_user():
    name = input("Your Username: ")
    email = input("Your Email: ")
    password = input("Your password: ")

    with open("Users.txt", "a", encoding="utf-8") as txt:
        txt.write(f"{name},{email},{password}\n")

    print("User created was successfuly!")


def login_user() -> bool:
    name = input("Your Username: ")
    email = input("Your Email: ")
    password = input("Your password: ")

    with open("Users.txt", "r", encoding="utf-8") as login:
        for line in login:
            user_data = line.strip("\n").split(",")
            if len(user_data) < 3:
                continue
            else:
                if name == user_data[0] and email == user_data[1] and password == user_data[2]:
                    print("Login successful")
                    return True

    print("Invalid username or password")
    return False


def menu_principal():
    print("\n\nWelcome to Main Menu\n\n")

    while True:
        print("[0] -> Logout\n[1] -> View list\n[2] -> Register item\n[3] -> Verify stock")
        choose_menu = int(input())
        match choose_menu:
            case 0:
                print("Logout successful")
                break
            case 1:
                print("See your market list")
                #market_list()
            case 2:
                print("Register the product here")
                register_product()
            case 3:
                print("Check your stock")
                check_stock()
            case _:
                print("Choose a valid option")


def register_product():
    name_product = input("Name of product: ")
    qtd_product = float(input("Quantity of product(L or kg): "))

# tem q ajustar pra colocar isso em um dicionário dentro de uma lista, e caso de erro

    with open("items_registered.txt", "a", encoding="utf-8") as txt:
        txt.write(f"{name_product}:{qtd_product}\n")

    print("Item successfuly registered!")

def check_stock():

    with open("items_registered.txt", "r", encoding="utf-8") as txt:
        content = txt.read()
    print(content)

if __name__ == "__main__":
    main()
