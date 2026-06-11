import unittest
import asyncio
from iac.core.base import BaseModule
from iac.core.engine import Engine
from iac.modules.observation.base import ObservationModule
from iac.modules.memory.base import MemoryModule

class TestCore(unittest.TestCase):
    def test_base_module_instantiation_fails(self):
        """No se debería poder instanciar BaseModule directamente."""
        with self.assertRaises(TypeError):
            BaseModule(name="test")

    def test_engine_registration(self):
        engine = Engine()
        obs = ObservationModule()
        engine.register_module(obs)
        self.assertIn("observation", engine.modules)
        self.assertEqual(engine.modules["observation"], obs)

    def test_engine_cycle(self):
        async def run_test():
            engine = Engine()
            engine.register_module(ObservationModule())
            engine.register_module(MemoryModule())

            result = await engine.run_cycle("raw data")
            # El resultado final debería ser el del último módulo
            # Observation: {"observation": "raw data"}
            # Memory: devuelve lo mismo que recibe
            self.assertEqual(result, {"observation": "raw data"})

        asyncio.run(run_test())

if __name__ == '__main__':
    unittest.main()
