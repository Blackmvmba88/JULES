import os
from iac.core.base import BaseModule, Content, ContentType
from typing import List, Dict, Any

class FileObserverModule(BaseModule):
    """
    Módulo de observación de archivos locales para comprender proyectos.
    """
    def __init__(self, name: str = "file_observer", root_path: str = "."):
        super().__init__(name)
        self.root_path = root_path

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # Si se pide observar un archivo o directorio específico
        file_requests = [c.data for c in input_content if "observar archivo" in str(c.data).lower()]

        new_contents = []
        for req in file_requests:
            # Extraer ruta simple (muy heurístico)
            parts = str(req).split()
            if len(parts) > 2:
                path = parts[-1]
                if os.path.exists(path):
                    if os.path.isfile(path):
                        with open(path, "r") as f:
                            new_contents.append(Content(
                                data=f"Archivo {path}:\n{f.read()}",
                                content_type=ContentType.CODE if path.endswith((".py", ".js", ".md")) else ContentType.TEXT,
                                metadata={"source": "file_observer", "path": path}
                            ))
                    elif os.path.isdir(path):
                        files = os.listdir(path)
                        new_contents.append(Content(
                            data=f"Directorio {path} contiene: {', '.join(files)}",
                            content_type=ContentType.SYSTEM,
                            metadata={"source": "file_observer", "path": path}
                        ))

        return input_content + new_contents
