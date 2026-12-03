# Tool Design for Reliable Function Calling with Genkit

Demo code for my DevFest Aba 2026 session.

The agent is a customer assistant for a small online store. There are four versions of it. The model and the system prompt are the same in all four. Only the tools change.

| Version | File | What changes |
|---|---|---|
| v1 | `shop/v1_hurried.py` | Six tools written in a hurry: vague names, one line descriptions, vague inputs |
| v2 | `shop/v2_described.py` | The same six jobs with clear names, descriptions and field descriptions |
| v3 | `shop/v3_reshaped.py` | Tools merged into three, with enums, ranges and an ID pattern in the schemas, and a new tool for finding orders by name |
| v4 | `shop/v4_boundaries.py` | The v3 tools with descriptions that also say when not to use them |

The model, system prompt and the loop live in `shop/app.py`. The fake products and orders are in `shop/data.py`.

## Setup

You need Python 3.10 or newer, Node.js for the Genkit CLI, and a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
npm install -g genkit-cli

export GEMINI_API_KEY=your-key   # Windows: set GEMINI_API_KEY=your-key
```

## Run it in the Developer UI

```bash
genkit start -- python main.py
```

Open http://localhost:4000. Each version is a flow (`v1_hurried_tools`, `v2_described_tools`, and so on). Run one with a question as the input, then open the trace to see the tool definitions the model received and every call it made.

## Run all the questions at once

```bash
python run_all.py          # every version, every question
python run_all.py v2       # one version
python run_all.py v2 3     # one version, one question
```

This prints the tools each version called for each question, the arguments it sent, and a table of call counts at the end.

The questions:

1. Do you have the Trail Runner in black, size 43? How much is it?
2. Where is my order? It's ORD-20417.
3. I ordered a backpack last week, my name is Jane Doe. Has it shipped?
4. How do I clean white sneakers?
5. Show me jackets under $80.

The model is not deterministic, so your runs may not match mine exactly. Run a question a few times and look at the pattern rather than a single answer.

## Changing the model

The model is set once in `shop/app.py`:

```python
MODEL = "googleai/gemini-flash-latest"
```
