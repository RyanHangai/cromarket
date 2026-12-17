import os


def main():
    print("Welcome to cromarket")

    print("Chosse a option:")

    while True:
        print("[0] -> Exit\n[1] -> Create account\n[2] -> Login")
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

    print("\nUser created was successfuly!")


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
                    print("\nLogin successful")
                    return True

    print("Invalid username or password")
    return False


def menu_principal():
    print("\n\nWelcome to Main Menu\n\n")

    while True:
        print("[0] -> Logout\n[1] -> View list\n[2] -> Register item\n[3] -> Verify stock")
        try:
            choose_menu = int(input())
        except ValueError:
            print("Choose a valid option")
            continue

        match choose_menu:
            case 0:
                print("Logout successful")
                break
            case 1:
                print("See your market list")
                market_list()
            case 2:
                print("Register the product here")
                register_product()
            case 3:
                print("Check your stock")
                check_stock()
            case _:
                print("Choose a valid option")


def register_product():

    while True:
        print("If you want to exit, type enter without typing anything")
        try:
            name_product = input("Name of product: ")
            if not name_product:
                print("Returning to main menu...")
                break
            qtd_product = float(input("Quantity of product(L or kg): "))
        except ValueError:
            print("Invalid quantity. Please enter a valid quantity in integer or float format.")
            continue

        with open("items_registered.txt", "a", encoding="utf-8") as txt:
            txt.write(f"{name_product}:{qtd_product}\n")

        print("Item successfuly registered!")


def check_stock():


    with open("items_registered.txt", "r", encoding="utf-8") as txt:
        content = txt.read()
    print(content)


def load_market_list():
    list_market = []

    if not os.path.exists("list_market.txt"):
        return list_market

    with open("list_market.txt", "r", encoding="utf-8") as txt:
        for line in txt:
            line = line.strip()
            if not line:
                continue
            name, qtd, status = line.split(":")
            list_market.append({
                "nome_produto": name,
                "quantidade": float(qtd),
                "status": status == "True",
            })

    return list_market


def save_market_list(list_market):
    with open("list_market.txt", "w", encoding="utf-8") as txt:
        txt.writelines(
            f"{product['nome_produto']}:"
            f"{product['quantidade']}:"
            f"{product['status']}\n"
            for product in list_market
        )


def market_list():
    list_market = load_market_list()

    while True:
        if not list_market:
            print("Ops, ainda não tem nada na lista de compras!")
        else:
            for index, product in enumerate(list_market, start=1):
                status = "[X]" if product["status"] else "[ ]"
                print(
                    f"[{index}] {product['nome_produto']} | "
                    f"{product['quantidade']} | {status}"
                )

        print("\n=================================")
        print("[A] Add product")
        print("[B] Delete product")
        print("[Z] Finish market list")
        print("[ENTER] Return to main menu")

        option = input("\nOption: ").strip().upper()

        if not option:
            break

        elif option == "A":
            name_product = input("Name of product: ").strip()

            if not name_product or ":" in name_product:
                print("Invalid product name!")
                continue

            try:
                qtd_product = float(input("Quantity: "))

                if qtd_product <= 0:
                    print("Invalid quantity!")
                    continue

            except ValueError:
                print("Invalid quantity!")
                continue

            list_market.append({
                "nome_produto": name_product,
                "quantidade": qtd_product,
                "status": False,
            })
            save_market_list(list_market)
            print("Product successfully added!")

        elif option == "B":
            try:
                number = int(input("Product number to delete: "))

                if 1 <= number <= len(list_market):
                    removed = list_market.pop(number - 1)
                    save_market_list(list_market)
                    print(f"{removed['nome_produto']} removed!")
                else:
                    print("Invalid product number!")

            except ValueError:
                print("Please enter a valid number!")

        elif option == "Z":
            remaining_products = []

            with open("items_registered.txt", "a", encoding="utf-8") as txt:
                for product in list_market:
                    if product["status"]:
                        txt.write(
                            f"{product['nome_produto']}:"
                            f"{product['quantidade']}\n"
                        )
                    else:
                        remaining_products.append(product)

            list_market = remaining_products
            save_market_list(list_market)
            print("Market list finalized!")
            break

        else:
            try:
                number = int(option)

                if 1 <= number <= len(list_market):
                    product = list_market[number - 1]
                    product["status"] = not product["status"]
                    save_market_list(list_market)
                    print(f"{product['nome_produto']} status updated!")
                else:
                    print("Invalid product number!")

            except ValueError:
                print("Invalid option!")




if __name__ == "__main__":
    main()
