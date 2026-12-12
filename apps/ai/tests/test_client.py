import json
from unittest.mock import patch

from django.test import TestCase

from apps.ai.clients.openai_client import chat


class OpenAIClientTests(TestCase):
    def test_the_request_names_this_app_so_the_provider_accepts_it(self):
        captured = {}

        class Response:
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return json.dumps({"choices": [{"message": {"content": "{\"reply\": \"ok\"}"}}]}).encode()

        def urlopen(request, timeout):
            captured["agent"] = request.get_header("User-agent")
            return Response()

        with patch.dict("os.environ", {"GROQ_API_KEY": "test-key"}, clear=False):
            with patch("apps.ai.clients.openai_client.urllib.request.urlopen", urlopen):
                chat("system", [{"role": "user", "content": "user"}], "model")

        self.assertEqual(captured["agent"], "restora")
