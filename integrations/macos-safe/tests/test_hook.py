import importlib.util
import os
import pathlib
import unittest
from unittest.mock import Mock

PLUGIN = pathlib.Path(__file__).parents[1] / "plugin" / "rudr9-ponytail" / "__init__.py"
spec = importlib.util.spec_from_file_location("rudr9_ponytail", PLUGIN)
module = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(module)


class PonytailHookTests(unittest.TestCase):
    def setUp(self):
        self.old_profile = os.environ.get("HERMES_PROFILE")
        self.old_mode = os.environ.get("PONYTAIL_DEFAULT_MODE")
        os.environ.pop("PONYTAIL_DEFAULT_MODE", None)

    def tearDown(self):
        for key, value in (("HERMES_PROFILE", self.old_profile),
                           ("PONYTAIL_DEFAULT_MODE", self.old_mode)):
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value

    def test_role_defaults(self):
        self.assertEqual(module.get_intensity("planner"), "ultra")
        self.assertEqual(module.get_intensity("architect"), "ultra")
        self.assertEqual(module.get_intensity("vcm"), "lite")
        self.assertEqual(module.get_intensity("builder"), "full")

    def test_environment_override_and_off(self):
        os.environ["PONYTAIL_DEFAULT_MODE"] = "off"
        self.assertEqual(module.get_intensity("planner"), "off")
        self.assertIsNone(module.pre_llm_call())

    def test_hook_uses_documented_context_return(self):
        os.environ["HERMES_PROFILE"] = "planner"
        result = module.pre_llm_call(session_id="test", user_message="hello")
        self.assertEqual(set(result), {"context"})
        self.assertIn("Ponytail (ultra)", result["context"])

    def test_registers_hook(self):
        ctx = Mock()
        module.register(ctx)
        ctx.register_hook.assert_called_once_with("pre_llm_call", module.pre_llm_call)


if __name__ == "__main__":
    unittest.main()
