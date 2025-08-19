import FlexSimPy
import sys

def export_tree_to_file(node, file, level=0):
    """
    Recursivamente escribe el nombre, clase y ruta de un nodo y todos sus subnodos
    a un archivo abierto, creando una representación visual del árbol de objetos.
    """
    indent = "    " * level  # 4 espacios por nivel de indentación
    try:
        node_name = node.name
        node_class = node.className
        node_path = node.path
        
        # Escribir la información del nodo actual en el archivo
        file.write(f"{indent}- {node_name} (Class: {node_class}, Path: {node_path})\n")

        # Si el nodo tiene subnodos, recursivamente llamar a la función para ellos
        if len(node.subnodes) > 0:
            for subnode in node.subnodes:
                export_tree_to_file(subnode, file, level + 1)

    except Exception as e:
        file.write(f"{indent}- !!! Error al acceder a las propiedades del nodo: {e}\n")

def main():
    """
    Función principal para conectar a FlexSim, recorrer el árbol del modelo,
    y exportar la estructura a un archivo de texto.
    """
    output_filename = "model_structure.txt"
    print(f"Iniciando la exportación de la estructura del modelo a '{output_filename}'...")

    try:
        flexsim = FlexSimPy.FlexSimPy()
        if not flexsim.isconnected():
            print("Error: No se pudo conectar a FlexSim.")
            return

        print("Conexión exitosa. Recorriendo el árbol del modelo...")

        # Abrir el archivo de salida para escribir con codificación UTF-8
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write("Exportación de la Estructura del Modelo de FlexSim\n")
            f.write("="*50 + "\n")
            # Iniciar el recorrido recursivo desde la raíz absoluta del modelo
            export_tree_to_file(flexsim.model.root, f)

        print(f"¡Éxito! La estructura del modelo ha sido exportada a '{output_filename}'.")
        print("Ahora puedes pedirle al asistente que lea y analice este archivo.")

    except Exception as e:
        print(f"Ocurrió un error: {e}")

    finally:
        if 'flexsim' in locals() and flexsim.isconnected():
            flexsim.close()
            print("Conexión cerrada.")

if __name__ == "__main__":
    main()
