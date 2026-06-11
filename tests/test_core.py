import unittest
import asyncio
from iac.core.base import BaseModule, Content, ContentType
from iac.core.engine import Engine
from iac.modules.observation.base import ObservationModule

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

    def test_engine_cycle(self):
        async def run_test():
            engine = Engine()
            engine.register_module(ObservationModule())

            input_data = [Content("raw data", ContentType.TEXT)]
            result = await engine.run_cycle(input_data)
            self.assertEqual(result[0].data, "raw data")

        asyncio.run(run_test())

if __name__ == '__main__':
    unittest.main()
