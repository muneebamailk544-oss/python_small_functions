def add_contact():
    name = input("Enter your name : ")
    phone = input("Enter your phone no : ")
    Email =input("Enter your email : ")

    with open("contact.txt", "a") as file:
        file.write(f"Name : {name}, Phone : {phone}, Email : {Email}\n")
        print("Contact added Successfully✅")       


def show_contact():
    try:
        with open("contact.txt", "r") as file:
            data = file.read()
            if data.strip() == "":
                print("No Contact Found!")
            else:
                print("\n------All Contact--------")
                print(data)
    except FileNotFoundError:
        print("No Contact Found (File not created yet!)\n")



