import importlib.util
import pathlib
import unittest

PLUGIN = pathlib.Path(__file__).parents[1] / "plugin" / "rudr9-ponytail" / "__init__.py"
spec = importlib.util.spec_from_file_location("rudr9_ponytail", PLUGIN)
module = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(module)


class PonytailHookTests(unittest.TestCase):
    def test_role_defaults(self):
        self.assertEqual(module.get_intensity("planner"), "ultra")
        self.assertEqual(module.get_intensity("architect"), "ultra")
        self.assertEqual(module.get_intensity("vcm"), "lite")
        self.assertEqual(module.get_intensity("builder"), "full")

    def test_environment_override(self):
        import os
        old = os.environ.get("PONYTAIL_DEFAULT_MODE")
        try:
            os.environ["PONYTAIL_DEFAULT_MODE"] = "off"
            self.assertEqual(module.get_intensity("planner"), "off")
            self.assertIsNone(module.pre_llm_call({"profile": "planner"}))
        finally:
            if old is None:
                os.environ.pop("PONYTAIL_DEFAULT_MODE", None)
            else:
                os.environ["PONYTAIL_DEFAULT_MODE"] = old

    def test_hook_injects_role_intensity(self):
        result = module.pre_llm_call({"profile": "planner"})
        self.assertEqual(result["metadata"]["ponytail_intensity"], "ultra")
        self.assertIn("Ponytail (ultra)", result["system_append"])


if __name__ == "__main__":
    unittest.main()
