from app.services.llm_adapter import OpenAIAdapter
from app.models.schemas import SummaryResponse
import textwrap

llm = OpenAIAdapter()

def summarize_text(text: str) -> SummaryResponse:
    if not text or text.strip() == "":
        return SummaryResponse(summary="", key_values={})
    prompt = (
        "Summarize the following lease text into a short summary and extract key fields (rent amount, renewal date, tenant obligations):\n\n"
        + text
        + "\n\nProvide a concise summary and a JSON object with keys: rent_amount, renewal_date, tenant_obligations."
    )
    generated = llm.generate(prompt, max_tokens=400)
    # NOTE: In production, validate/parse the JSON portion of the response.
    kv = {}
    return SummaryResponse(summary=textwrap.shorten(generated, width=1000, placeholder="..."), key_values=kv)
