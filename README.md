# Call Transcript Action Agent

[English](README.md) | [Español](README.es.md)

A deterministic baseline that converts call or meeting transcripts into structured action items, owners, due-date text, open questions, risks, and decisions.

## What it does

- Recognizes explicit commitment patterns in English and Spanish.
- Separates action items, questions, risks, and decisions.
- Preserves the original sentence for auditability.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
call-transcript-action-agent examples/transcript.txt
```

## Example

```text
Owner: Alice
Task: send the revised proposal
Due: 2026-09-02
```

## Design

The project exposes a deterministic Python core and a small command-line interface. It has no mandatory external services and can be extended through adapters without changing its decision logic.

## Limitations

- Only explicit linguistic patterns are extracted.
- Relative dates are preserved as text and are not resolved to a timezone.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Author

Carlos Perasso

## License

MIT
