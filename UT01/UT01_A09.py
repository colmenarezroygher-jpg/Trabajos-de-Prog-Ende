""""Desglose de una cantidad de segundos"""
#Constantes
SEGUNDOS_POR_DIAS = 86400
SEGUNDOS_POR_HORAS = 3600
SEGUNDOS_POR_MINUTOS = 60

#Variables
segundos_totales =  200000
horas = (segundos_totales %86400) // 3600
minutos = (segundos_totales % 3600) // 60
segundos = segundos_totales % 60
dias = segundos_totales // 86400

#prints

print(horas,"h", minutos,"m", segundos,"s")
print(dias,"d", horas,"h", minutos,"m", segundos,"s")

#Resultados
#7384 segundos_totales
#2 h 3 m 4 s

#59 segundos_totales
#0 h 0 m 59 s

#3600 segundos_totales
#1 h 0 m 0 s

#86399 segundos_totales
#23 h 59 m 59 s

#200000 segundos_totales añadiendo la variable de dias
#2 d 7 h 33 m 20 s