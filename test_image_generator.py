import base64
import os
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from image_generator import generate_recipe_image


class GenerateRecipeImageTests(unittest.TestCase):
    def test_generates_and_decodes_finished_dish_image(self):
        image_bytes = b"fake png bytes"
        response = SimpleNamespace(
            data=[
                SimpleNamespace(
                    b64_json=base64.b64encode(image_bytes).decode("ascii")
                )
            ]
        )
        client = SimpleNamespace(
            images=SimpleNamespace(generate=Mock(return_value=response))
        )

        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"}):
            with patch("image_generator.OpenAI", return_value=client) as openai:
                result = generate_recipe_image("番茄炒蛋", ["番茄", "雞蛋"])

        self.assertEqual(result, image_bytes)
        openai.assert_called_once_with(api_key="test-key")
        request = client.images.generate.call_args.kwargs
        self.assertEqual(request["model"], "gpt-image-2.5-sunburst")
        self.assertIn("番茄炒蛋", request["prompt"])
        self.assertIn("番茄", request["prompt"])
        self.assertEqual(request["size"], "1024x1024")

    def test_requires_api_key_before_request(self):
        with patch.dict(os.environ, {}, clear=True):
            with patch("image_generator.OpenAI") as openai:
                with self.assertRaisesRegex(RuntimeError, "OPENAI_API_KEY"):
                    generate_recipe_image("番茄炒蛋", ["番茄", "雞蛋"])

        openai.assert_not_called()


if __name__ == "__main__":
    unittest.main()
