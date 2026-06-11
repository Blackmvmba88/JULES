from typing import List, Dict, Any
from iac.core.base import BaseModule, Content

class Engine:
    """
    Orquestador central de la IAC.
    Maneja el flujo de datos multimodal entre los módulos.
    """

    def __init__(self):
        self.modules: Dict[str, BaseModule] = {}
        self.global_context: Dict[str, Any] = {
            "history": [],
            "current_goal": None,
            "system_state": {}
        }

    def register_module(self, module: BaseModule):
        """Registra un nuevo módulo en el motor."""
        self.modules[module.name] = module

    async def run_cycle(self, input_contents: List[Content]) -> List[Content]:
        """
        Ejecuta un ciclo cognitivo completo.
        """
        current_contents = input_contents

        # Flujo cognitivo orquestado ampliado
        order = [
            "observation",
            "memory",
            "context",
            "planning",
            "reasoning",
            "image_gen",
            "speech",
            "execution",
            "learning"
        ]

        for module_name in order:
            if module_name in self.modules:
                module = self.modules[module_name]
                current_contents = await module.process(current_contents, self.global_context)

        # Actualizar historial en el contexto global
        self.global_context["history"].extend(current_contents)
        return current_contents
