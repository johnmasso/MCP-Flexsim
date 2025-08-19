from fastmcp import FastMCP
import FlexSimPy
import io

# --- Lógica de Extracción de FlexSim ---
def export_tree_to_string(node, string_io, level=0):
    """
    Recursivamente escribe la estructura del árbol del modelo en un objeto StringIO.
    """
    indent = "    " * level
    try:
        node_name = node.name
        node_class = node.className
        node_path = node.path
        string_io.write(f"{indent}- {node_name} (Class: {node_class}, Path: {node_path})\n")
        if len(node.subnodes) > 0:
            for subnode in node.subnodes:
                export_tree_to_string(subnode, string_io, level + 1)
    except Exception as e:
        string_io.write(f"{indent}- !!! Error al acceder a las propiedades del nodo: {e}\n")

# --- Definición del Servidor MCP ---
mcp = FastMCP(
    name="FlexSimConnector",
    description="Un servidor para analizar y interactuar con modelos de FlexSim."
)

@mcp.tool
def analyze_model(model_path: str) -> str:
    """
    Analiza un archivo de modelo de FlexSim (.fsm) y devuelve su estructura de objetos.

    :param model_path: La ruta absoluta al archivo .fsm del modelo de FlexSim.
    :return: Una cadena de texto con la estructura jerárquica del modelo.
    """
    flexsim = None
    try:
        string_io = io.StringIO()
        string_io.write("Exportación de la Estructura del Modelo de FlexSim\n")
        string_io.write("="*50 + "\n")

        # Iniciar FlexSim y conectar
        flexsim = FlexSimPy.FlexSimPy()
        if not flexsim.isconnected():
            return "Error: No se pudo establecer la conexión con FlexSim."

        # Cargar el modelo especificado
        flexsim.loadmodel(model_path)
        
        # Iniciar el recorrido recursivo desde la raíz del modelo
        export_tree_to_string(flexsim.model.root, string_io)

        # Devolver el contenido del StringIO como un string
        return string_io.getvalue()

    except Exception as e:
        return f"Ocurrió un error durante el análisis del modelo: {e}"
    finally:
        # Asegurarse de que FlexSim se cierre siempre
        if flexsim and flexsim.isconnected():
            flexsim.quit() # Usamos quit() para cerrar la aplicación de FlexSim

# --- Punto de Entrada para Ejecutar el Servidor ---
if __name__ == "__main__":
    mcp.run()
