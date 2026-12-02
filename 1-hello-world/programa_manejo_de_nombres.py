def get_encode_name(name: str):
    char_index_two = name[1]
    print(char_index_two)

    last_two_letters = name[-2:]
    print(f"last 2 letters: {last_two_letters}")

    return f"{char_index_two.upper()}.{last_two_letters}"


nombre1 = "Juan"
nombre2 = "Pablo"
nombre3 = "Enrique"

print(
    f"{get_encode_name(nombre1)}_{get_encode_name(nombre2)}_{get_encode_name(nombre3)}"
)
