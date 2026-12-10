contacts = {
    "amar" : "0100101010", 
    "umar" : "9287364454", 
    "omuy" : "0293859837"
}

print("Contact: ", contacts)
print("Amars phone: ", contacts["amar"])
print("Umars phone: ", contacts.get("umar"))

print("Unknown: ", contacts.get("Unknown"))

contacts["Nila"] = "9384762873"

contacts["amar"] = "77777777676"

remove = contacts.pop["Umar"]

print("Removed: ", remove)
print("Updated: ", contacts)

name = input("Enter a name to search: ")

if name in contacts:
    print("Phone: ", contacts[name])
else:
    print("Contact not found")

print("===Conatct Box===")

for name, number in contacts.item():
    print(name, "-", number)