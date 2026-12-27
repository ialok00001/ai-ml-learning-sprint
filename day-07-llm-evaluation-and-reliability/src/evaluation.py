"""Score RAG answers and summarise the errors."""


def load_questions(path):
    """Read questions.jsonl into a list of dicts."""
    raise NotImplementedError("load_questions")


def run_configuration(questions, answer_fn, config):
    """Answer every question and return one row per question.

    Record latency, and record an exception as a failed row: do not let it stop
    the run or disappear from the results.
    """
    raise NotImplementedError("run_configuration")


def token_f1(prediction, reference):
    """Word-overlap F1 after lowercasing and splitting on whitespace.

    A cheap baseline. When does it disagree with your own judgement?
    """
    raise NotImplementedError("token_f1")


def judge_answer(question, answer, reference, evidence, model):
    """LLM-as-a-judge: return scores that follow evals/rubric.md."""
    raise NotImplementedError("judge_answer")


def cohens_kappa(labels_a, labels_b):
    """Agreement between two labellers, corrected for chance."""
    raise NotImplementedError("cohens_kappa")
