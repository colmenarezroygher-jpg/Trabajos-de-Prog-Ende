"""Pide la contraseña hasta que se escribe la correcta."""

CLAVE = "python26"
intentos = 0
texto = input("Contraseña: ")

while texto != CLAVE:
   intentos += 1

print("Contraseña incorrecta")
print("Acceso concedido en el intento", intentos)

