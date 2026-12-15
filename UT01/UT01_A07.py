"""Presupuesto de vallado y césped de una parcela."""
#codigo antiguo

print("Parcela de", 32.5, "x", 18, "metros")
print("Vallado:", (32.5 * 2 + 18 * 2) * 12.75, "euros")
print("Césped:", 32.5 * 18 * 4.25, "euros")

#codigo nuevo

largo = 32.5
ancho = 18
precio_cesped = 4.25
precio_valla = 12.75
area = largo * ancho
perimetro  = (largo + ancho) * 2
coste_valla = perimetro * precio_valla
coste_cesped = area * precio_cesped
precio_total = coste_valla + coste_cesped
print("Parcela ", largo, "x", ancho)
print("Vallado:", coste_valla, "euros")
print("Césped:", coste_cesped, "euros")
print("Total:", precio_total)
