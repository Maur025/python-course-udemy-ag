usernames = ["andres", "admin", "pepe", "josefa"]
passwords = ["1234", "12345", "123", "abcde"]

user = input("Ingrese el username: ")
password = input("Ingrese una clave: ")

authenticated = False

for i in range(len(usernames)):
    if user == usernames[i] and password == passwords[i]:
        authenticated = True
        break

    # print(i)

if authenticated:
    print(f"Bienvenido Usuario {user}, ha iniciado sesion con exito")
else:
    print("Username o password incorrecto! \nLo sentimos, requiere autenticacion")
