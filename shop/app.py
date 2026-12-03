"""The parts that never change between versions: the model, the system prompt and the loop."""

from pydantic import BaseModel
from genkit import Genkit
from genkit_google_genai import GoogleAI

MODEL = "googleai/gemini-flash-latest"

SYSTEM_PROMPT = (
    "You are the customer assistant for an online store that sells shoes, bags and jackets. "
    "Help customers with questions about products and orders. Keep answers short."
)

ai = Genkit(plugins=[GoogleAI()], model=MODEL)


class ToolCall(BaseModel):
    name: str
    input: dict | str | None = None


class Answer(BaseModel):
    answer: str
    tool_calls: list[ToolCall]


async def ask(tools: list, question: str) -> Answer:
    res = await ai.generate(system=SYSTEM_PROMPT, prompt=question, tools=tools, max_turns=8)
    calls = []
    for msg in res.messages:
        for part in msg.content:
            req = part.tool_request
            if req is not None:
                calls.append(ToolCall(name=req.name, input=req.input))
    answer = res.text
    if not answer and str(res.finish_reason).endswith("failed"):
        # For example, the model sent an argument that failed the tool's schema.
        answer = f"[generation failed] {res.finish_message or ''}".strip()
    return Answer(answer=answer, tool_calls=calls)
