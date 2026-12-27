# Evaluation rubric

Score every answer by hand on a sample before trusting any automated judge.

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Correctness | | | |
| Faithfulness (supported by the retrieved evidence) | | | |
| Completeness | | | |

## Error categories

Give each failed answer one main category.

| Code | Meaning | Caused by |
|---|---|---|
| `retrieval_miss` | Relevant evidence not retrieved | Retrieval |
| `evidence_ignored` | Evidence retrieved but not used | Generation |
| `unsupported_claim` | Claim not backed by the evidence | Generation |
| `incomplete` | Partly answered | |
| `ambiguous_question` | The question has several readings | Dataset |
| `wrong_refusal` | Refused although evidence was available | Generation |

A correct refusal, when the evidence really is insufficient, is a success.

## Labelling notes

- Labeller:
- Date:
- Borderline decisions:
