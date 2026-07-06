phone_book = {
    "1111111111": "Amal",
    "2222222222": "Mohammed",
    "3333333333": "Khadijah",
    "4444444444": "Abdullah",
    "5555555555": "Rawan",
    "6666666666": "Faisal",
    "7777777777": "Layla"
}

def is_valid_number(number):
    if len(number) == 10 and number.isdigit():
        return True
    else:
        return False

def find_name_by_number():
    number = input("Enter the phone number: ")
    if is_valid_number(number):
        if number in phone_book:
            print(phone_book[number])
        else:
            print("Sorry, the number is not found")
    else:
        print("This is invalid number")

def find_number_by_name():
    name = input("Enter the name: ")
    for number, person_name in phone_book.items():
        if person_name == name:
            print(number)
            return
    print("Sorry, the name is not found")

def add_new_contact():
    new_name = input("Add new name: ")
    new_number = input("Add new number: ")
    if is_valid_number(new_number):
        phone_book[new_number] = new_name
        print("Contact added successfully!")
    else:
        print("This is invalid number")

find_name_by_number()
find_number_by_name()
add_new_contact()