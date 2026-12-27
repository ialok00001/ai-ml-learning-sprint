"""Turn retrieved chunks into a grounded answer."""

PROMPT_TEMPLATE = """\
TODO: write the instructions. Cover: use only the context, cite the chunk ids,
and say so when the context does not contain the answer.

Context:
{context}

Question: {question}
Answer:"""


def build_prompt(question, chunks):
    """Label each chunk with its id and fill in PROMPT_TEMPLATE."""
    raise NotImplementedError("build_prompt")


def generate(prompt, model, options=None):
    """Call the local Ollama model and return its text."""
    raise NotImplementedError("generate")


def answer_question(question, index, config):
    """Run the whole pipeline.

    Return {"answer": str, "sources": [chunk ids], "timings": {step: seconds}}.
    Days 7, 8 and 11 rely on this shape.
    """
    raise NotImplementedError("answer_question")
