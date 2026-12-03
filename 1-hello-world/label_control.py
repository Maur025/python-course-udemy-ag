for number in range(10):
    # if number == 5:
    #     break

    # if number == 5:
    #     pass

    if number == 5:
        continue

    print(number)


users = ["Andrea", "Pedro", "Anonimo", "Maria", "Diego"]

for user in users:
    if user == "Anonimo":
        print("Usuario restringido")
        continue

    print(f"Bienvenido, {user}")
