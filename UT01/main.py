#print(round(3.14159, 2), round(2.5), round(3.5))

#print("08","08","2004", sep="/")
#print("Cargando", end="")
#print("[...]", end="")
#print("listo")

importe = 123433.856


print(f"{importe:,.2f}")
print(f"{importe:_.2f}")
europeo = f"{importe:_.2f}".replace(".",",").replace(",",".")

print(europeo)

print(f"{' Inventario ':=^32}")

