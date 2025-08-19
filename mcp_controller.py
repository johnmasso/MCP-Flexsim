
import FlexSimPy
import sys

def main():
    """
    Función principal para controlar un modelo de FlexSim.
    """
    try:
        # --- PASO 1: Conectar con FlexSim ---
        # Al ejecutar desde dentro de FlexSim, esto nos da el control del modelo actual.
        flexsim = FlexSimPy.FlexSimPy()

        if not flexsim.isconnected():
            print("Error: No se pudo establecer la conexión con FlexSim.")
            return

        print("Conexión con FlexSim establecida.")

        # --- PASO 2: Cargar un modelo (Opcional si ya está abierto) ---
        # Si ejecutas este script en un modelo ya abierto en FlexSim,
        # no necesitas cargarlo. Si quieres abrir uno específico, descomenta las siguientes líneas.
        # model_path = "C:\Ruta\Completa\A\Tu\Modelo.fsm"
        # flexsim.loadmodel(model_path)
        # print(f"Modelo '{model_path}' cargado.")

        # --- PASO 3: Controlar y ejecutar la simulación ---
        flexsim.reset()
        print("Modelo reseteado.")

        run_time = 10000  # Tiempo de simulación en segundos
        flexsim.run(run_time)
        print(f"Simulación ejecutada por {run_time} segundos.")

        # --- PASO 4: Leer datos del modelo ---
        # Reemplaza "MODEL:/Tools/Queue1" con la ruta al nodo que quieres leer.
        # Puedes obtener esta ruta haciendo clic derecho en un objeto en FlexSim y seleccionando "Copy Node Path".
        node_path_to_read = "MODEL:/Tools/Queue1"
        
        node = flexsim.getnode(node_path_to_read)
        
        if node:
            # .value obtiene el valor numérico (ej: contenido, estado)
            # .name obtiene el nombre del nodo
            node_value = node.value
            print(f"El valor del nodo '{node.name}' en '{node_path_to_read}' es: {node_value}")
        else:
            print(f"No se pudo encontrar el nodo en la ruta: {node_path_to_read}")

        # --- PASO 5: Escribir datos en el modelo (Ejemplo) ---
        # Reemplaza con la ruta al nodo que quieres modificar.
        # node_path_to_write = "MODEL:/Tools/Queue1>variables/maxcontent"
        # new_value = 150
        # write_node = flexsim.getnode(node_path_to_write)
        # if write_node:
        #     write_node.value = new_value
        #     print(f"Se cambió el valor en '{node_path_to_write}' a {new_value}.")
        # else:
        #     print(f"No se pudo encontrar el nodo para escribir en: {node_path_to_write}")


    except Exception as e:
        print(f"Ocurrió un error en la ejecución del script: {e}")

    finally:
        # --- PASO 6: Cerrar la conexión ---
        # Es una buena práctica cerrar la conexión cuando el script termina.
        if 'flexsim' in locals() and flexsim.isconnected():
            flexsim.close()
            print("Conexión con FlexSim cerrada.")

if __name__ == "__main__":
    main()
