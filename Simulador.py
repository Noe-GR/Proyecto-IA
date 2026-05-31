# simulador.py
# Simulador de llamadas entrantes.
# Recibe únicamente un número telefónico y, consultando el registro de spam,
# decide si la llamada se PASA, se ADVIERTE o se BLOQUEA.
# Uso: python Simulador.py 5580031230
import os #Para verificar si existe el archivo de registro.
import sys #Para leer el número que se pasa como parámetro en la terminal.
import json #Para cargar el registro de números en formato JSON.

ARCHIVO_REGISTRO = 'registro_spam.json' #Archivo donde Main.py guarda los números y su riesgo.
UMBRAL_BLOQUEO = 85 #Riesgo (en %) a partir del cual la llamada se bloquea.
UMBRAL_ADVERTENCIA = 40 #Riesgo (en %) a partir del cual la llamada se advierte.

def cargar_registro():
    #Cargamos el registro de números generado por el sistema principal.
    if os.path.exists(ARCHIVO_REGISTRO): #Si el archivo existe lo leemos.
        with open(ARCHIVO_REGISTRO, 'r') as archivo: #Abrimos el archivo en modo lectura.
            return json.load(archivo) #Devolvemos el contenido como diccionario.
    return {} #Si no existe, devolvemos un diccionario vacío.

def simular_llamada(numero, registro=None):
    #Decide qué hacer con una llamada entrante basándose solo en el número y el registro.
    #Si no se recibe un registro, lo cargamos desde disco (modo independiente).
    if registro is None:
        registro = cargar_registro() #Cargamos el registro de números conocidos.

    print("\n" + "="*50)
    print(f"LLAMADA ENTRANTE: {numero}")
    print("="*50)

    #Si el número NO está en el registro, lo tratamos como desconocido/limpio y dejamos pasar la llamada.
    if numero not in registro:
        print("✅ PASAR  -> Número no registrado. Conectando llamada...")
        return

    #Si el número SÍ está en el registro, usamos el riesgo guardado para decidir.
    riesgo = registro[numero]['riesgo'] #Recuperamos el nivel de riesgo almacenado.

    if riesgo >= UMBRAL_BLOQUEO:
        print(f" BLOQUEAR -> Riesgo {riesgo}%. Llamada bloqueada automáticamente (spam).")
    elif riesgo >= UMBRAL_ADVERTENCIA:
        print(f" ADVERTIR -> Riesgo {riesgo}%. Posible spam, contesta con precaución.")
    else:
        #Caso poco común: registrado pero con riesgo bajo; lo dejamos pasar.
        print(f" PASAR  -> Riesgo {riesgo}%. Riesgo bajo, conectando llamada...")

#Si el script se ejecuta directamente, leemos el número desde la terminal.
if __name__ == '__main__':
    #El número puede venir como parámetro (python Simulador.py 5580031230) o se solicita al usuario.
    if len(sys.argv) > 1: #Si se pasó un argumento en la terminal, lo usamos.
        numero = sys.argv[1].strip()
    else: #Si no, lo pedimos directamente.
        numero = input("Número de la llamada entrante: ").strip()

    #Validamos que el número contenga solo dígitos y tenga al menos 10.
    if not numero.isdigit() or len(numero) < 10:
        print("Error: ingresa un número válido de al menos 10 dígitos.")
    else:
        simular_llamada(numero)
