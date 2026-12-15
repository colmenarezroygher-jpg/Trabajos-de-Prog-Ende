"""Tabla de compras"""
#Constantes
IVA = 0.21

#Variable de Portatil
concepto_1 = "Portatil"
precio_1 = 849.00
unidades_1 = 1
importe_1 = precio_1 * unidades_1

print(concepto_1, "en", importe_1, "Euros")

#Variable de Raton
concepto_2 = "Raton"
precio_2 = 19.95
unidades_2 = 2
importe_2 = precio_2 * unidades_2

print(concepto_2, "en", importe_2, "Euros")

#Variable de Monitor
concepto_3 = "Monitor"
precio_3 = 189.90
unidades_3 = 2
importe_3 = precio_3 * unidades_3

print(concepto_3, "en", importe_3, "Euros")

#Variables de el precio
base_imponible = importe_1 + importe_2 + importe_3
base_iva = base_imponible * IVA
total = base_imponible + base_iva

print("Precio", total, "de", "Euros")

print(f"{' Disponible ':=^36}")
print(f"{'Concepto':<10}{'Uds.':^7}{'Precio':>7}{'Importe':>10}")
print("-" * 36)
print(f"{concepto_1:<10}{unidades_1:^7}{precio_1:>7.2f}€{importe_1:>10.2f}€".replace(".",","))
print(f"{concepto_2:<10}{unidades_2:^7}{precio_2:>7.2f}€{importe_2:>10.2f}€".replace(".",","))
print(f"{concepto_3:<10}{unidades_3:^7}{precio_3:>7.2f}€{importe_3:>10.2f}€".replace(".",","))
print("-" * 36)
print(f"{'Base imponible':<10}{base_imponible:>21.2f}€".replace(".",","))
print(f"{'Iva':<10}{base_iva:25.2f}€".replace(".",","))
print(f"{'Total':<10}{total:25.2f}€".replace(".",","))
print("-" * 36)