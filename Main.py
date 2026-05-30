# main.py
import os #para verificar si existe un archivo en el sistema
import joblib #Para guardar/cargar modelos entrenados en disco.
import pandas as pd
from Model import entrenar_modelo  #función importada de otro archivo 

ARCHIVO_MODELO = 'modelo_spam.pkl' #Nombre del archivo donde se guarda el modelo entrenado.

def inicializar_sistema():
    #Cargamos el modelo y las columnas esperadas.
    if os.path.exists(ARCHIVO_MODELO):
        print("Cargando modelo existente...")
        modelo = joblib.load(ARCHIVO_MODELO) #Cargamos con joblib.load
        #Extraemos los nombres de las columnas directo del CSV
        #Excepto es_spam
        columnas_modelo = pd.read_csv('dataset_telefonos.csv').drop('es_spam', axis=1).columns
    else:
        print("Entrenando un nuevo modelo...") 
        modelo, columnas_modelo = entrenar_modelo() #Entrena un nuevo modelo llamando a entrenar_modelo()
        joblib.dump(modelo, ARCHIVO_MODELO) #Guarda ese modelo en disco (joblib.dump)
        
    return modelo, columnas_modelo #Devuelve el modelo y las columnas de entrada.

def iniciar_interfaz():
    #Muestramos un encabezado del sistema.
    print("\n" + "="*50)
    print("SISTEMA DE DETECCIÓN DE SPAM")
    print("="*50)
    
    modelo, columnas_modelo = inicializar_sistema() #Inicializa el modelo.
    
    #Definimos un bucle interactivo
    while True:
        entrada_numero = input("\nIngresa el número (o 'salir'): ") #Pide al usuario un número telefónico
        if entrada_numero.lower() == 'salir': break #Salir (finaliza programa)
            
        longitud = len(entrada_numero) #Calcula la longitud del número.
        
        try:
            #Solicitamos datos adicionales: frecuencia de llamadas, hora y reportes
            frecuencia = int(input("¿Llamadas al día?: "))
            hora = int(input("¿Hora de la llamada (0 a 23)?: "))
            reportes = int(input("¿Reportes de spam?: "))
            
            #Creamos un DataFrame instantáneo de una sola fila con los datos puros
            df_nuevo = pd.DataFrame([[longitud, frecuencia, hora, reportes]], columns=columnas_modelo)
            
            #Predice si es spam (1) o normal (0)
            prediccion = modelo.predict(df_nuevo)[0]
            
            #Muestra el resultado con un mensaje claro.
            print(f"\nRESULTADO: El número {entrada_numero} -> ", end="")
            print("¡Cuidado! SPAM" if prediccion == 1 else "Normal")

        #Manejo errores si el usuario ingresa texto en lugar de números.    
        except ValueError:
            print("Error: Ingresa únicamente números (ejemplo, hora: 14 para las 2 PM).")

#Si el script se ejecuta directamente, inicia la interfaz interactiva.
if __name__ == '__main__':
    iniciar_interfaz()