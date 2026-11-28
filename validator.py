ordered_chars = ("abcdefghijklmnopqrstuvwxyz", "0123456789")

while True:
    password = input("Ingrese una contraseña segura: ")
    chunks = [password.lower()[i:i + 3] for i in range(len(password) - 2)]

    if len(password) < 8:
        print("La contraseña debe tener 8 o mas caracteres")

    elif not any(char.isupper() for char in password):
        print("Debe tener por lo menos una mayuscula")

    elif not any(char.islower() for char in password):
        print("Debe tener por lo menos una minuscula")

    elif not any(char.isdigit() for char in password):
        print("Debe tener por lo menos un numero")

    elif any(chunk in order or chunk in order[::-1] for order in ordered_chars for chunk in chunks):
        print("No puede tener secuencias como 123, 321, abc o cba")

    else:
        print("La contraseña cumple los requisitos")
        break
