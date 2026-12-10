def show_profile(name, hobby, age, country):

    print("Name: ", name)
    print("Hobby: ", hobby)
    print("Age: ", age)
    print("Country: ", country)

name = input("Enter your name: ")
hobby = input("Enter your hobby: ")
age = int(input("Enter your age: "))
country = input("Enter your country: ")

show_profile(name, hobby, age, country)