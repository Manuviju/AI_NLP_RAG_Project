from app.services.llm_adapter import OpenAIAdapter
from app.models.schemas import RuleExplainRequest, RuleExplainResponse

llm = OpenAIAdapter()

def explain_rule(req: RuleExplainRequest) -> RuleExplainResponse:
    prompt = (
        f"Explain the following legal clause in plain language for a {req.perspective}."
        f"{' Jurisdiction: ' + req.jurisdiction if req.jurisdiction else ''}\n\nClause:\n{req.clause_text}\n\n"
        "Explain what it means, who it applies to, and list required actions and timelines."
    )
    out = llm.generate(prompt, max_tokens=400)
    return RuleExplainResponse(plain_language=out, actions_required=[], applicability="")
