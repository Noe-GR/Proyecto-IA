# model.py
import pandas as pd #Para manejar datos en forma de tabla
from sklearn.model_selection import train_test_split #Divide el dataset en entrenamiento y prueba.
from sklearn.tree import DecisionTreeClassifier #Modelo de árbol de decisión para clasificación.
from sklearn.metrics import accuracy_score, classification_report #Métricas para evaluar el modelo.

#Definimos una función llamada entrenar_modelo que recibe la ruta del dataset 
def entrenar_modelo(ruta_dataset='dataset_telefonos.csv'): 
    #Cargamos el dataset en un DataFrame de pandas.
    df = pd.read_csv(ruta_dataset)
    
    #Separamos en X y Y 
    X = df.drop('es_spam', axis=1) #X: todas las columnas excepto es_spam (las características).
    y = df['es_spam'] #y: la columna es_spam (la etiqueta a predecir: spam o no spam).
    
    #Partimos los datos
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) #Divide los datos en entrenamiento (80%) y prueba (20%).
    
    #Entrenamos el Árbol
    clasificador = DecisionTreeClassifier(max_depth=4, random_state=42) #Creamos un árbol de decisión con profundidad máxima de 4 niveles.
    clasificador.fit(X_train, y_train) #Entrena el modelo con los datos de entrenamiento.
    
    #Evaluamos
    predicciones = clasificador.predict(X_test)
    print(f"Precisión global: {accuracy_score(y_test, predicciones) * 100:.2f}%\n") #Calcula la precisión global (porcentaje de aciertos) y la imprime.
    print(classification_report(y_test, predicciones, target_names=['Normal', 'Spam'])) #Muestra un informe de clasificación con métricas como precision, recall y f1-score para cada clase
    
    # Devuelve el modelo entrenado y los nombres de las columnas usadas como características.
    return clasificador, X.columns

#Si el archivo se ejecuta directamente, llama a la función entrenar_modelo() y entrena el modelo usando el dataset.
if __name__ == '__main__':
    entrenar_modelo()