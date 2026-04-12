# Technical Overview

## Problem framing

The useful target is:

"rebuild structured research figures into editable PPT objects"

The wrong target is:

"perfectly recover any screenshot into the original editable design source"

That distinction matters because research figures are much more structured than posters or general design images.

## Why research figures are a good entry point

Typical research framework figures contain:

- limited element types
- regular alignment
- repeated blocks
- explicit arrows and flow
- simple color regions
- small but OCR-friendly labels

That makes template-based reconstruction realistic.

## Public demo workflow

1. Generate a transformer-style input figure.
2. Run OCR to capture label text and bounding boxes.
3. Rebuild the layout as PPT-native shapes and text boxes.
4. Export an editable PPT and an optional preview image.

## Recommended MVP scope

Support first:

- single-image input
- single-slide PPT output
- text labels
- rounded rectangles and containers
- arrows and connectors
- repeated blocks for research diagrams

Defer for later:

- arbitrary SVG tracing
- complex illustrations
- formula-heavy dense pages
- low-resolution noisy screenshots

## What is hard in practice

The hard part is not writing a `.pptx` file.

The hard parts are:

- reliable OCR on small academic labels
- recovering connector topology
- mapping repeated structures into templates
- defining fallback behavior for complex shapes

## Success criteria

This kind of system is useful if it reduces figure redrawing time from tens of minutes to a quick edit pass on top of an automatically generated editable slide.
