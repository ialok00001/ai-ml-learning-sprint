# Sprint retrospective

The general review is in [`notes/weekly-review.md`](../../notes/weekly-review.md). Use this page for the final application.

## Architecture

Describe or draw the path of a request: API → retrieval → prompt → model → response.

## How it behaves

| Situation | Expected | Observed |
|---|---|---|
| Normal question | 200 with sources | |
| Empty question | 422 | |
| Ollama stopped | 503 with a clear message | |
| No relevant evidence | Says so | |

## Can someone else run it?

Follow the README in a fresh environment and note every step that was missing.

## Two or three strongest experiments

1.
2.
3.

## The one to continue, and why
