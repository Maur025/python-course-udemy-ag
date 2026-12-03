def main():
    name = input("Introduce tu nombre: ")
    # print(f"Hola, {name}")

    price = int(input("Introduce el precio del producto en dolares: "))
    # print(f"El valor final {price} dolares")

    weight = float(input("Ingresa el peso en gramos: "))
    # print(f"Pesa {weight} gramos.")

    print(f"Producto_ {name} \nPrecio: {price} USD \nPeso: {weight} gramos")


try:
    main()
except ValueError:
    print("Error: debes introducir bien los datos, decimales es con punto!")
    main()
