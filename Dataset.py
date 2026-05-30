# dataset.py
import pandas as pd #Para manejar datos en forma de tabla
import numpy as np #Para operaciones matematicas
import random #Para generar valores aleatorios

def generar_dataset(n_muestras=1000): #Creamos una lista de datos iteradoa a 1000 veces
    datos = []
    
    for _ in range(n_muestras):
        #Definimos probabilidades
        es_spam = np.random.choice([1, 0], p=[0.3, 0.7]) #Probabilidad de 30% es spam vs 70% es no spam
        
        #Caracteristicas de un numero sospechoso (spam)
        if es_spam == 1:
            longitud = random.choices([10, 11, 12, 13], weights=[0.4, 0.3, 0.2, 0.1])[0]  #Numero de digitos (10 a 13), Mayor probabilidad de 10 digitos.
            frecuencia = random.randint(40, 200) #Numero de llamadas (alta frecuencia)
            #Utilizamos formato de 24 horas (0 a 23)
            hora = np.random.choice([0, 1, 2, 3, 4, 5, 22, 23]) #Definimos horarios sospechosos (0 a 5 am) (22 a 23 pm)
            reportes = random.randint(10, 150) #Definimos numero de reportes 
        
        #Caracteristicas de un numero limpio (no spam)
        else:
            longitud = 10  #Numero de digitos (fijo en 10)
            frecuencia = random.randint(1, 15) #Numero de llamadas al dia (baja frecuencia)
            hora = random.randint(8, 20) #Definimos horarios limpios (8 am a 20 pm)
            reportes = random.choices([0, 1, 2], weights=[0.9, 0.08, 0.02])[0] #Definimos numero de reportes (mayor probabilidad de 0 reportes)
            
        datos.append([longitud, frecuencia, hora, reportes, es_spam]) #Agregamos filas 

    #Creamos el dataframe     
    df = pd.DataFrame(datos, columns=[
        'longitud_numero', 'frecuencia_llamadas', 'hora_llamada', 'reportes_usuarios', 'es_spam' #Cada registro se guarda con estas columnas
    ])
    return df

#Ejecucion del modulo
if __name__ == '__main__':
    df_telefonos = generar_dataset(1000) #Genra 1000 muestras
    df_telefonos.to_csv('dataset_telefonos.csv', index=False) #Guarda el dataset
    print("Dataset numérico generado exitosamente.") #Imprime en pantalla
    print(df_telefonos.head())