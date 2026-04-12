# research-figure-to-editable-ppt

A small public demo for turning a research-style architecture figure into an editable PowerPoint slide.

This repository packages the afternoon prototype into a clean public example:

- a synthetic transformer-style input figure
- an OCR-assisted reconstruction script
- an editable PPT output
- a short technical note on scope, constraints, and next steps

## What this demo is

This project demonstrates a practical framing for the problem:

- not "recover any screenshot into the original source file"
- but "rebuild structured research figures into editable PPT objects"

The current public sample focuses on a canonical transformer-style architecture diagram, because it is safer to publish than a private user-provided figure and still exercises the same workflow.

## Repository layout

- `scripts/generate_transformer_sample.py`: generates a public transformer-style input figure
- `scripts/build_transformer_editable_ppt.py`: rebuilds that figure into editable PPT objects
- `docs/technical-overview.md`: feasibility note and MVP scope
- `examples/transformer_sample/input/`: public input figure
- `examples/transformer_sample/output/`: generated PPT, preview image, and OCR dump

## Quick start

1. Install dependencies:

   `pip install -r requirements.txt`

2. Generate the public sample figure:

   `python scripts/generate_transformer_sample.py --out examples/transformer_sample/input/transformer_architecture_demo.png`

3. Build the editable PPT demo:

   `python scripts/build_transformer_editable_ppt.py --image examples/transformer_sample/input/transformer_architecture_demo.png --out examples/transformer_sample/output/transformer_architecture_editable.pptx --preview examples/transformer_sample/output/transformer_architecture_preview.png --ocr-json examples/transformer_sample/output/transformer_architecture_ocr.json`

## Current scope

High-confidence elements for this demo:

- labels and text boxes
- rounded rectangles and grouped blocks
- arrows and directional links
- repeated research-diagram structures
- PPT-native editable shapes

Out of scope for this version:

- arbitrary poster reconstruction
- freeform curves and illustration-heavy layouts
- perfect SVG recovery of every image
- universal one-click restoration for all figure types

## Notes

- OCR is used as a lightweight signal and exported as JSON for inspection.
- The reconstruction slide uses PPT-native objects rather than raw image tracing.
- Preview export depends on desktop PowerPoint and works best on Windows.

## Why a transformer sample

The original private demo used a user-provided research figure. For the public repository, the sample is replaced with a self-generated transformer-style architecture figure so the code, workflow, and outputs can be shared cleanly.
