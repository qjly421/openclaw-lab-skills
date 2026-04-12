---
name: research-figure-to-editable-ppt
description: Rebuild structured research figures into editable PowerPoint slides. Use for architecture diagrams, framework figures, and pipeline illustrations where the goal is PPT-native editable objects rather than perfect source recovery.
---

# Research Figure To Editable PPT

## Intended use

Use this skill when the user wants to:

- turn a research figure into an editable PPT slide
- validate a screenshot-to-PPT reconstruction workflow
- generate a public-safe demo for architecture diagrams
- package OCR-assisted reconstruction outputs for sharing

This skill is designed for structured research figures, not posters or arbitrary design images.

## Capabilities

- generate a synthetic transformer-style public sample figure
- run OCR and export text detections as JSON
- rebuild the figure as PPT-native editable shapes and text boxes
- export an editable `.pptx`
- optionally export a preview image via desktop PowerPoint on Windows

## Typical workflow

1. Generate or provide an input figure.
2. Run OCR to inspect labels and bounding boxes.
3. Rebuild the main structure in PowerPoint-native objects.
4. Export PPT and preview artifacts.
5. Review what should remain editable versus what should be left as bitmap fallback.

## Scripts

### Generate public sample

`python scripts/generate_transformer_sample.py --out examples/transformer_sample/input/transformer_architecture_demo.png`

### Build editable PPT

`python scripts/build_transformer_editable_ppt.py --image examples/transformer_sample/input/transformer_architecture_demo.png --out examples/transformer_sample/output/transformer_architecture_editable.pptx --preview examples/transformer_sample/output/transformer_architecture_preview.png --ocr-json examples/transformer_sample/output/transformer_architecture_ocr.json`

## Safety and privacy rules

- Do not publish user-provided private figures without explicit approval.
- Prefer synthetic or public-safe examples for demos.
- Do not include local auth artifacts, machine-specific login files, or token files.
- Check outputs for accidental leakage of usernames, local absolute paths, or private project names before publishing.

## References

- `docs/technical-overview.md`
- `references/privacy-checklist.md`
- `examples/transformer_sample/`
