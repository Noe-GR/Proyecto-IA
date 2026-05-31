# main.py
import os #para verificar si existe un archivo en el sistema
import json #Para guardar/cargar el registro de números en formato JSON.
import joblib #Para guardar/cargar modelos entrenados en disco.
import pandas as pd
from datetime import datetime #Para registrar la fecha en que se marca un número.
from Model import entrenar_modelo  #función importada de otro archivo
from Simulador import simular_llamada #Función que simula una llamada entrante usando el registro.

ARCHIVO_MODELO = 'modelo_spam.pkl' #Nombre del archivo donde se guarda el modelo entrenado.
ARCHIVO_REGISTRO = 'registro_spam.json' #Nombre del archivo donde se guarda la lista negra de números.
UMBRAL_PROBABILIDAD = 0.85 #A partir de este riesgo el número se considera spam de alto riesgo (bloquear).
UMBRAL_ADVERTENCIA = 0.40 #A partir de este riesgo el número se registra como riesgo medio (advertir).

def cargar_registro():
    #Cargamos el registro de números marcados como spam.
    if os.path.exists(ARCHIVO_REGISTRO): #Si el archivo ya existe lo leemos.
        with open(ARCHIVO_REGISTRO, 'r') as archivo: #Abrimos el archivo en modo lectura.
            return json.load(archivo) #Devolvemos el contenido del JSON como diccionario.
    return {} #Si no existe, devolvemos un diccionario vacío.

def guardar_registro(registro):
    #Guardamos el registro actualizado en disco.
    with open(ARCHIVO_REGISTRO, 'w') as archivo: #Abrimos el archivo en modo escritura.
        json.dump(registro, archivo, indent=4, ensure_ascii=False) #Escribimos el diccionario como JSON con formato legible.

def modo_simulador(registro):
    #Sub-modo que simula llamadas entrantes usando el registro ya cargado en memoria.
    print("\n--- MODO SIMULADOR DE LLAMADAS ---")
    print("Escribe un número para simular la llamada entrante (o 'volver' para regresar).")
    while True:
        numero = input("\nLlamada entrante (o 'volver'): ").strip() #Pide el número de la llamada.
        if numero.lower() == 'volver': break #Regresa al menú principal.
        if not numero.isdigit() or len(numero) < 10: #Valida el número.
            print("Error: ingresa un número válido de al menos 10 dígitos.")
            continue
        simular_llamada(numero, registro) #Decide pasar/advertir/bloquear con el registro actual.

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
    registro = cargar_registro() #Carga la lista negra de números ya marcados como spam.

    #Definimos un bucle interactivo
    while True:
        entrada_numero = input("\nIngresa el número (o 'salir', o '/simulador'): ").strip() #Pide al usuario un número telefónico
        if entrada_numero.lower() == 'salir': break #Salir (finaliza programa)

        if entrada_numero.lower() == '/simulador': #Entra al modo simulador de llamadas.
            modo_simulador(registro)
            continue

        if not entrada_numero.isdigit() or len(entrada_numero) < 10:
            print("Error: ingresa un número válido de al menos 10 dígitos.")
            continue

        #Revisamos primero el registro: si el número ya está marcado, lo declaramos spam sin más preguntas.
        if entrada_numero in registro:
            datos_previos = registro[entrada_numero] #Recuperamos los datos guardados del número.
            print(f"\nRESULTADO: El número {entrada_numero} -> ¡Cuidado! SPAM (ya registrado el {datos_previos['fecha']}, riesgo {datos_previos['riesgo']}%)")
            continue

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
            #Calcula la probabilidad de que sea spam (columna 1) y la pasa a porcentaje.
            probabilidad = modelo.predict_proba(df_nuevo)[0][1] * 100

            #Muestra el resultado con un mensaje claro incluyendo el nivel de riesgo.
            print(f"\nRESULTADO: El número {entrada_numero} -> ", end="")
            if prediccion == 1:
                print(f"¡Cuidado! SPAM (riesgo {probabilidad:.0f}%)")
            else:
                print(f"Normal (riesgo {probabilidad:.0f}%)")

            #Si el riesgo alcanza el umbral de advertencia, guardamos el número (y su riesgo) en el registro.
            #Así el registro contiene tanto números de riesgo medio (advertir) como alto (bloquear).
            if probabilidad >= UMBRAL_ADVERTENCIA * 100:
                registro[entrada_numero] = {
                    'riesgo': round(probabilidad), #Guardamos el nivel de riesgo redondeado.
                    'fecha': datetime.now().strftime('%Y-%m-%d') #Guardamos la fecha en que se marcó.
                }
                guardar_registro(registro) #Persistimos el registro actualizado en disco.
                print(f"-> Número agregado al registro (riesgo {probabilidad:.0f}%).")

        #Manejo errores si el usuario ingresa texto en lugar de números.
        except ValueError:
            print("Error: Ingresa únicamente números (ejemplo, hora: 14 para las 2 PM).")

#Si el script se ejecuta directamente, inicia la interfaz interactiva.
if __name__ == '__main__':
    iniciar_interfaz()