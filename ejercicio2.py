import json
import requests
import matplotlib.pyplot as plt

def bar_plot(lista_userId, lista_completed):
    """
    Genera un gráfico de barras mostrando la cantidad de títulos completados por usuario.
    """
    fig = plt.figure(figsize=(10, 6)) # Aumentamos el tamaño para mejor visibilidad
    fig.suptitle('Títulos completados por usuario', fontsize=16)
    ax = fig.add_subplot(111)

    ax.bar(lista_userId, lista_completed, label='Cantidad de títulos', color='skyblue')
    ax.set_facecolor('whitesmoke')
    ax.legend()
    plt.xlabel('ID de Usuario', fontsize=12)
    plt.ylabel('Títulos Completados', fontsize=12)
    plt.xticks(lista_userId) # Asegura que todos los IDs de usuario se muestren
    plt.yticks(range(0, max(lista_completed) + 5, 5)) # Ajusta los ticks del eje Y para una mejor lectura
    plt.grid(axis='y', linestyle='--', alpha=0.7) # Añade una cuadrícula suave en el eje Y
    plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # Ajusta el layout para evitar solapamientos
    plt.show()

if __name__ == '__main__':
    print("Bienvenidos a otra clase con Python")
    
    url = "https://jsonplaceholder.typicode.com/todos"

    # --- 1. Extracción de Datos (Extract) ---
    print(f"\nRealizando petición a la URL: {url}")
    try:
        response = requests.get(url)
        response.raise_for_status() # Levanta una excepción para errores HTTP (4xx o 5xx)
        data = response.json() # Convierte la respuesta JSON a un objeto Python
        print("Datos obtenidos exitosamente de la API.")
    except requests.exceptions.RequestException as e:
        print(f"Error al conectar con la API: {e}")
        print("Por favor, verifica tu conexión a internet o la URL de la API.")
        exit() # Sale del programa si no se pueden obtener los datos

    # --- 2. Transformación de Datos (Transform) ---
    # Inicializamos un diccionario para contar los títulos completados por cada usuario.
    # Los userId van del 1 al 10.
    completed_tasks_by_user = {i: 0 for i in range(1, 11)}

    print("Procesando datos para contar títulos completados por usuario...")
    for entry in data:
        user_id = entry['userId']
        is_completed = entry['completed']
        
        if is_completed and user_id in completed_tasks_by_user:
            completed_tasks_by_user[user_id] += 1
            
    # Verificación de los datos procesados (opcional, pero útil para depuración)
    print("\nCantidad de títulos completados por cada usuario:")
    for user_id, count in completed_tasks_by_user.items():
        print(f"Usuario {user_id}: {count} títulos completados")

    # Preparamos los datos para el gráfico de barras
    lista_userId = sorted(list(completed_tasks_by_user.keys())) # IDs de usuario ordenados
    lista_completed = [completed_tasks_by_user[user_id] for user_id in lista_userId] # Cantidades correspondientes

    # --- 3. Carga de Datos / Visualización (Load) ---
    print("\nGenerando gráfico de barras...")
    bar_plot(lista_userId, lista_completed)

    print("\nTerminamos")
    