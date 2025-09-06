# JSON ETL [Python]
# Ejercicios de práctica

# Autor: Ing.Jesús Matías González
# Version: 2.0

# IMPORTANTE: NO borrar los comentarios
# que aparecen en verde con el hashtag "#"

import json


def serializar():
    print("Funcion que genera un archivo JSON")
    # JSON Serialize
    # Armar un JSON que represente los datos personales
    # de su persona (puede invitar los datos sino quiere exponer
    # información confidencial)

    # Debe armar un JSON que tenga como datos
    # nombre, apellido, DNI
    # Dentro debe tener una lista donde coloque cantidad de elementos de vestir
    # ejemplo -->
    #  { "prenda": "zapatilla", "cantidad": 4 }
    #  { "prenda": "remeras", "cantidad": 12 }
    # Que su lista de prendas dentro del JSON tenga al menos 2 prendas

    # json_data = {...}

    # Una vez que finalice el JSON realice un "dump" para almacenarlo en
    # un archivo que usted defina

    # Observe el archivo y verifique que se almaceno lo deseado

    # Creamos el diccionario con los datos personales y la lista de prendas
    json_data = {
        "nombre": "Héctor",
        "apellido": "Hualpa",
        "DNI": "32400822",
        "elementos_vestir": [
            {
                "prenda": "campera",
                "cantidad": 6
            },
            {
                "prenda": "pantalón",
                "cantidad": 4
            },
            {
                "prenda": "zapatos",
                "cantidad": 4
            }
        ]
    }

    # Realizamos un "dump" para almacenar el JSON en un archivo
    with open('mi_persona.json', 'w') as jsonfile:
        json.dump(json_data, jsonfile, indent=4) # Usamos indent para una mejor legibilidad

    print("Archivo 'mi_persona.json' generado exitosamente.")


def deserializar():
    print("Funcion que lee un archivo JSON")
    # JSON Deserialize
    # Basado en la función anterior debe abrir y leer el contenido
    # del archivo y guardarlo en un objeto JSON utilizando el método
    # load()

    # Luego debe convertir ese JSON data en json_string utilizando
    # el método "dumps" y finalmente imprimir en pantalla el resultado
    # Recuerde utilizar indent=4 para poder observar mejor el resultado
    # en pantalla y comparelo contra el JSON que generó en la función anterior

    # Abrimos y leemos el contenido del archivo JSON
    try:
        with open('mi_persona.json', 'r') as jsonfile:
            json_data = json.load(jsonfile)
    except FileNotFoundError:
        print("Error: El archivo 'mi_persona.json' no fue encontrado. Asegúrate de ejecutar 'serializar()' primero.")
        return

    # Convertimos el objeto JSON (json_data) a una cadena JSON (json_string)
    json_string = json.dumps(json_data, indent=4)

    # Imprimimos el resultado en pantalla
    print("\nContenido del archivo 'mi_persona.json':")
    print(json_string)

    print("\nComparación con el JSON generado en la función anterior:")
    print("El resultado impreso debería ser idéntico al contenido del archivo 'mi_persona.json' generado por la función 'serializar'.")


if __name__ == '__main__':
    print("Bienvenidos a otra clase con Python")
    
    serializar()
    deserializar()

    print("\nTerminamos")