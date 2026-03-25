def say_hello(name):
    print("Este script se ejecuta solo si el script es ejecutado de forma directa")
    print(f'Hola {name}')

if __name__ == '__main__':
    print(f'Hello world!')
    say_hello('Mauro')