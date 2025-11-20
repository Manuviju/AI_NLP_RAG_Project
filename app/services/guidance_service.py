from app.services.llm_adapter import OpenAIAdapter
from app.models.schemas import GuidanceRequest, GuidanceResponse

llm = OpenAIAdapter()

def provide_guidance(req: GuidanceRequest) -> GuidanceResponse:
    prompt = (
        f"A user has performed the following action: {req.event_type}. Context: {req.context}. "
        f"Jurisdiction: {req.jurisdiction}. Role: {req.user_role}. Provide a step-by-step legal and procedural guidance."
    )
    out = llm.generate(prompt, max_tokens=400)
    steps = [s.strip() for s in out.splitlines() if s.strip()]
    return GuidanceResponse(steps=steps, legal_references=[], risks=[])
