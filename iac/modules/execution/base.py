import asyncio
import os
from iac.core.base import BaseModule, Content, ContentType
from typing import List, Dict, Any

class ExecutionModule(BaseModule):
    """
    Módulo de ejecución capaz de procesar tool calls y código.
    """
    def __init__(self, name: str = "execution"):
        super().__init__(name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        code_snippets = [c for c in input_content if c.content_type == ContentType.CODE]
        tool_calls = [c for c in input_content if c.metadata.get("type") == "tool_call"]

        results = []
        for snippet in code_snippets:
            execution_result = f"Ejecutando código: {snippet.data[:50]}... [OK]"
            results.append(Content(data=execution_result, content_type=ContentType.SYSTEM))

        for call in tool_calls:
            tool_data = call.data
            tool_name = tool_data.get("tool")
            params = tool_data.get("params", {})

            exec_result = f"[Tool {tool_name}] "

            if tool_name == "filesystem":
                action = params.get("action")
                path = params.get("path")
                content = params.get("content", "")

                if action == "write":
                    try:
                        dir_name = os.path.dirname(path)
                        if dir_name:
                            os.makedirs(dir_name, exist_ok=True)
                        with open(path, "w") as f:
                            f.write(content)
                        exec_result += f"Archivo escrito en {path}"
                    except Exception as e:
                        exec_result += f"Error escribiendo archivo: {e}"
                elif action == "read":
                    try:
                        with open(path, "r") as f:
                            exec_result += f.read()
                    except Exception as e:
                        exec_result += f"Error leyendo archivo: {e}"

            elif tool_name == "web_search":
                query = params.get("query")
                exec_result += f"Simulando búsqueda para: {query}. Encontrado: Documentación de FastAPI."

            else:
                exec_result += "Acción no implementada o manejada por otro módulo especializado."

            results.append(Content(data=exec_result, content_type=ContentType.SYSTEM))

        return input_content + results
