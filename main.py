"""Registers one flow per version so they sit side by side in the Genkit Developer UI.

Run with:  genkit start -- python main.py
"""

from shop import v1_hurried, v2_described, v3_reshaped, v4_boundaries
from shop.app import Answer, ai, ask


@ai.flow()
async def v1_hurried_tools(question: str) -> Answer:
    return await ask(v1_hurried.TOOLS, question)


@ai.flow()
async def v2_described_tools(question: str) -> Answer:
    return await ask(v2_described.TOOLS, question)


@ai.flow()
async def v3_reshaped_tools(question: str) -> Answer:
    return await ask(v3_reshaped.TOOLS, question)


@ai.flow()
async def v4_boundaries_tools(question: str) -> Answer:
    return await ask(v4_boundaries.TOOLS, question)


async def main() -> None:
    pass


if __name__ == "__main__":
    ai.run_main(main())
