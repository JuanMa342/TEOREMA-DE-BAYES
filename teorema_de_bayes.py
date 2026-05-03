print('''Vamos a resolver un Problema utilizando el Teorema de Bayes.

El problema va a ser un laboratotio clínico que va a ofrecer una prueba para detectar una 
enfermedad rara. Se sabe que la prevalencia de la enfermedad en la población es del 1% 
(oséa la Probabilidad de enfermedad sería del 1%) y que si una persona tiene la enfermedad 
la prueba le va a dar un resultado positivo en el 95% delos casos (oséa que la sensibilidad 
de la prueba es del 95%); y si una persona NO tiene la enfermedad la prueba aún puede dar un 
resultado positivo en el 10% de los casos (esta es la tasa de falsos positivos). Un paciente 
se realiza la prueba y el resultado es positivo, entonces queremos calcular la probabilidad 
de que el paciente realmente tenga la enfermedad dado que la prueba fue positiva, usando el 
Teorema de Bayes.
''')

# Vamos a definir las Probabilidades conocidas de acuerdo al problema
P_Enfermedad = 0.01
P_Positivo_dado_Enfermedad = 0.95
P_Positivo_dado_No_Enfermedad = 0.1

# Vamos a calcular la Probabilidad de No tener la Enfermedad
P_No_Enfermedad = 1 - P_Enfermedad

# Vamos a calcular la Probabilidad Total de que la Prueba sea positiva
P_Positivo = (P_Positivo_dado_Enfermedad*P_Enfermedad)+(P_Positivo_dado_No_Enfermedad*P_No_Enfermedad)

# Vamos a aplicar el Teorema de Bayes para calcular la probabilidad de la enfermedad dado positivo
P_Enfermedad_dado_Positivo = (P_Positivo_dado_Enfermedad*P_Enfermedad)/P_Positivo

# Mostramos en pantalla los resultados de "P_Positivo" y de "P_Enfermedad_dado_Positivo"
print(P_Positivo,P_Enfermedad_dado_Positivo)
print("En caso que la Prueba de Positivo (hay un 10% de que pase esto); hay un 8,7% de que el paciente realmente tenga la enfermedad.")