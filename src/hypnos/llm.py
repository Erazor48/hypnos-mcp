"""The language model: Qwen3.5-4B (Q4_K_M) served by Ollama on this machine."""

import json
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass

MODEL = os.environ.get("HYPNOS_MODEL", "qwen3.5:4b-q4_K_M")
URL = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
# Ollama runs every model with 4,096 tokens of context unless the request asks for more, whatever the
# model supports; a longer prompt is cut without warning.
NUM_CTX = int(os.environ.get("HYPNOS_NUM_CTX", "8192"))


class ModelUnavailable(RuntimeError):
    pass


@dataclass
class Reply:
    message: dict
    prompt_tokens: int
    output_tokens: int
    seconds: float


class Ollama:
    def __init__(self, model: str = MODEL, url: str = URL, num_ctx: int = NUM_CTX, temperature: float = 0.7,
                 seed: int | None = None, num_predict: int = 512):
        self.model, self.url = model, url
        # top_p and top_k are the values Qwen recommends without thinking.
        self.options = {"num_ctx": num_ctx, "temperature": temperature, "top_p": 0.8, "top_k": 20,
                        "num_predict": num_predict}
        if seed is not None:
            self.options["seed"] = seed

    def chat(self, messages: list[dict], tools: list[dict] | None = None) -> Reply:
        # Thinking off: with it the 4B wrote twice as many tokens before a recall call and made the same calls.
        body = {"model": self.model, "messages": messages, "stream": False, "think": False, "options": self.options}
        if tools:
            body["tools"] = tools
        request = urllib.request.Request(f"{self.url}/api/chat", data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json"})
        start = time.perf_counter()
        try:
            with urllib.request.urlopen(request, timeout=900) as response:
                data = json.loads(response.read())
        except urllib.error.URLError as e:
            raise ModelUnavailable(f"Ollama does not answer at {self.url} ({e}). Start it with `ollama serve` "
                                   f"and pull the model with `ollama pull {self.model}`.") from e
        return Reply(data["message"], data.get("prompt_eval_count", 0), data.get("eval_count", 0),
                     time.perf_counter() - start)
