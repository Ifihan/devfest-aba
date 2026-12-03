"""Asks the same five questions to every version and prints which tools were called.

  python run_all.py              all versions, all questions
  python run_all.py v2           one version
  python run_all.py v2 3         one version, one question
"""

import asyncio
import json
import sys

from shop import v1_hurried, v2_described, v3_reshaped, v4_boundaries
from shop.app import ask

VERSIONS = {"v1": v1_hurried, "v2": v2_described, "v3": v3_reshaped, "v4": v4_boundaries}

QUESTIONS = [
    "Do you have the Trail Runner in black, size 43? How much is it?",
    "Where is my order? It's ORD-20417.",
    "I ordered a backpack last week, my name is Jane Doe. Has it shipped?",
    "How do I clean white sneakers?",
    "Show me jackets under $80.",
]


def short(inp) -> str:
    if isinstance(inp, dict):
        inp = {k: v for k, v in inp.items() if v is not None}
    return json.dumps(inp, ensure_ascii=False)


async def main() -> None:
    versions = [sys.argv[1]] if len(sys.argv) > 1 else list(VERSIONS)
    questions = [int(sys.argv[2])] if len(sys.argv) > 2 else range(1, len(QUESTIONS) + 1)
    summary = []
    for v in versions:
        print(f"\n=== {v} ===")
        for n in questions:
            q = QUESTIONS[n - 1]
            try:
                res = await ask(VERSIONS[v].TOOLS, q)
                calls, answer = res.tool_calls, res.answer
            except Exception as e:  # a bad argument can fail schema validation, which is worth seeing too
                calls, answer = [], f"ERROR: {e}"
            print(f"\nQ{n}. {q}")
            for c in calls:
                print(f"   -> {c.name}({short(c.input)})")
            if not calls:
                print("   -> no tools")
            print(f"   {answer.strip()[:300]}")
            summary.append((v, n, len(calls)))
    if len(versions) > 1:
        print("\nTool calls per question")
        print("      " + "".join(f"Q{n:<4}" for n in questions))
        for v in versions:
            print(f"{v:<6}" + "".join(f"{c:<5}" for vv, _, c in summary if vv == v))


if __name__ == "__main__":
    asyncio.run(main())
