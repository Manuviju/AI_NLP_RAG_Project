# OpenAI adapter for text generation
# Uses openai.ChatCompletion (gpt-3.5/4) or Chat Completions endpoint depending on availability.
import os
import openai
from app.config import settings

class OpenAIAdapter:
    def __init__(self):
        api_key = settings.OPENAI_API_KEY or os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise EnvironmentError("OPENAI_API_KEY not set. Provide the key via environment or .env file.")
        openai.api_key = api_key
        # optional: set organization via env var OPENAI_ORG_ID
        self.model = "gpt-4" if False else "gpt-3.5-turbo"  # change as per licensing

    def generate(self, prompt: str, max_tokens: int = 256, temperature: float = 0.2) -> str:
        # Use Chat Completions API for more structured prompts
        response = openai.ChatCompletion.create(
            model=self.model,
            messages=[{"role": "system", "content": "You are a helpful legal assistant."},
                      {"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature,
            n=1,
        )
        text = response['choices'][0]['message']['content'].strip()
        return text
