r"""Terminus 2 with an open model on Tinker. Same prompts and behavior as Harbor 0.6.1's Terminus 2.

Harbor's own Tinker client breaks with current Tinker packages when the model thinks: replies arrive in parts
instead of as text, cut-off replies go unnoticed, and cost is recorded as zero. This fixes those three things
and saves the model's thinking.

Use, with TINKER_API_KEY set. This leaves the normal Harbor install alone:
    PYTHONPATH=. uvx --from 'harbor[daytona,tinker]==0.6.1' --with daytona==0.170.0 --with tinker==0.43.0 \
        --with tinker-cookbook==0.8.5 harbor run --agent-import-path harness.tinker_terminus:TinkerTerminus -m Qwen/Qwen3.5-4B ...
"""
from harbor.agents.terminus_2.terminus_2 import Terminus2
from harbor.llms.tinker import TinkerLLM

# USD per million tokens (input, output) and the longest reply: https://thinkingmachines.ai/tinker/pricing/, read 2026-12-26.
# Cached input is cheaper, but Tinker doesn't say what was cached, so recorded costs are an upper limit.
# The bigger models think longer, so they get room for longer replies.
MODELS = {
    "Qwen/Qwen3.5-4B": (0.10, 0.50, 8192),
    "Qwen/Qwen3.8-27B": (0.50, 3.50, 16384),
    "deepseek-ai/DeepSeek-V4.1-Flash-1017:peft:262144": (0.35, 1.40, 16384),
    "thinkingmachines/Inkling-2-Mini": (0.15, 0.50, 16384),
}
CONTEXT = 65536


class TextRenderer:
    """Passes everything to the real renderer, but returns replies as plain text and keeps the thinking aside."""

    def __init__(self, renderer):
        self._renderer, self.thinking = renderer, None

    def __getattr__(self, name):
        return getattr(self._renderer, name)

    def parse_response(self, tokens):
        message, ended = self._renderer.parse_response(tokens)
        content = message.get("content") or ""
        self.thinking = None
        if not isinstance(content, str):
            self.thinking = "".join(p["thinking"] for p in content if p["type"] == "thinking") or None
            content = "".join(p["text"] for p in content if p["type"] == "text")
        return {**message, "content": content}, ended is True or getattr(ended, "is_clean", False)


class PricedTinkerLLM(TinkerLLM):
    def __init__(self, model_name, **kwargs):
        *self._price, longest = MODELS[model_name]
        super().__init__(model_name, context_limit=CONTEXT - longest, max_tokens=longest, **kwargs)
        self._renderer = TextRenderer(self._renderer)

    async def call(self, *args, **kwargs):
        reply = await super().call(*args, **kwargs)
        used = reply.usage
        used.cost_usd = (used.prompt_tokens * self._price[0] + used.completion_tokens * self._price[1]) / 1e6
        reply.reasoning_content = self._renderer.thinking
        return reply


class TinkerTerminus(Terminus2):
    def __init__(self, *args, **kwargs):
        # The default of 8000 is too late here: the request for a summary itself no longer fits.
        kwargs.setdefault("proactive_summarization_threshold", 16000)
        super().__init__(*args, **kwargs)

    def _init_llm(self, *, model_name, temperature, collect_rollout_details, **_):
        return PricedTinkerLLM(model_name, temperature=temperature, collect_rollout_details=collect_rollout_details)
