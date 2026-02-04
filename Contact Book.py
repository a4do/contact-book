contacts = {}
contacts["Alice"] = "555-0101"
contacts["Bob"] = "555-0102"
contacts["Charlie"] = "555-0103"
print("Names in contact book:")
for name in contacts.keys():
    print(f"- {name}")
search_name = input("\nEnter a name to search for: ")

if search_name in contacts:
    print(f"Phone number for {search_name}: {contacts[search_name]}")
else:
    print(f"Contact '{search_name}' not found.")