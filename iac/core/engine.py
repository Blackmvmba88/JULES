from typing import List, Dict, Any
from iac.core.base import BaseModule

class Engine:
    """
    Orquestador central de la IAC.
    Maneja el flujo de datos entre los diferentes módulos cognitivos.
    """

    def __init__(self):
        self.modules: Dict[str, BaseModule] = {}
        self.global_context: Dict[str, Any] = {}

    def register_module(self, module: BaseModule):
        """Registra un nuevo módulo en el motor."""
        self.modules[module.name] = module

    async def run_cycle(self, initial_input: Any):
        """
        Ejecuta un ciclo cognitivo completo a través de los módulos registrados.
        Por ahora, sigue un flujo lineal básico de demostración.
        """
        current_data = initial_input

        # El orden de ejecución idealmente sería dinámico o basado en dependencias.
        # En esta fase inicial, simplemente iteramos sobre los módulos registrados.
        for name, module in self.modules.items():
            current_data = await module.process(current_data, self.global_context)

        return current_data
