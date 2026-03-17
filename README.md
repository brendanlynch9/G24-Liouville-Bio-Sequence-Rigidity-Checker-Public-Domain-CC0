# G24-Liouville-Bio-Sequence-Rigidity-Checker-Public-Domain-CC0
Deterministic method for detecting engineered biological sequences via high-precision manifold seating. Zero divergence = natural; invariant shatter = attributed. Extend with archival (PREMIS) of natural refs for RAG-style nearest-neighbor confirmation.

# G24-Liouville Sequence Rigidity Checker

This repository contains a set of experimental Python scripts exploring high-precision arithmetic and geometric invariants for analyzing biological sequences (e.g., DNA strings). The approach maps hashed sequence data to a high-dimensional coordinate on a conceptual "Liouville manifold" and computes a theoretical spectral signature based on fixed mathematical constants. It then checks for exact alignment (zero divergence) versus small persistent deviations.

**Important: This is experimental mathematical exploration only.** It is not a validated bioinformatics tool, not intended or tested for real-world pathogen detection, attribution, forensic analysis, clinical use, national security applications, or any diagnostic/security purpose. No claims are made about its performance, accuracy, reliability, or usefulness on actual biological data.

## Core Modality

The scripts implement a deterministic, high-precision computation inspired by concepts from number theory, high-dimensional geometry, and cryptographic hashing:

1. **Coordinate Mapping** — A biological sequence (e.g., DNA string) is hashed (using SHA3-512 or similar) to produce a large integer, then reduced modulo a large power of 10 to yield a high-entropy coordinate `N`.
2. **Spectral Signature Calculation** — A theoretical value `Λ_theory` is computed as:
Λ_theory = TARGET_FLOOR × N × (25 / (2π)) × Ω(N)
textwhere:
- `TARGET_FLOOR` ≈ 0.0031189899999999998701782910615065702586434781551361 (a fixed constant used throughout)
- `25/(2π)` is referred to as the "G24-Liouville volume"
- `Ω(N) = ln(N) / (ln(N) + 0.000406)` is a small entropy-density adjustment
3. **Divergence Check** — An "observed" value is compared to `Λ_theory`. In simulation:
- Exact match (divergence = 0 within precision) → labeled "natural seating"
- Small invariant offset (e.g., 1e-45 to 1e-80 added) → labeled "topological shatter" or divergence detected
4. **Hardening Features** (in various scripts):
- Recursive checks with coordinate offsets
- Deep mantissa inspection (hundreds of digits)
- Tail parity/checksum
- Perturbation simulations to test brittleness

Scripts progressively increase precision (mpmath dps 70–1000+) and add features like nodal invariance, shatter index (first mismatched digit), and daemon-style verification logic (originally from an unrelated secure-handshake concept).

## Included Scripts (examples)

- `DarpaG24BioAttribution.py` / variants — Core attribution sieve with mantissa-level comparison and verdict output
- `bitFlip.py` / `daemon.py` — Perturbation/brittle checks and gatekeeper logic
- `handshake.py` / `manifest.py` — Signature generation and zero-divergence verification
- Others — Isogeny synchronization, prime anchoring, Planck-scale tests, etc. (some unrelated to sequences but sharing the same mathematical substrate)

## Installation / Usage

```bash
# Requires Python 3 + mpmath (pip install mpmath)
python DarpaG24BioAttribution.py  # or whichever script
Usage is for demonstration only — input example DNA strings (e.g., repeated "ATGC"), observe printed verdicts/divergences. No real datasets are included or processed.
Legal Disclaimers & Notices

NO WARRANTY: This software is provided "as is" without any warranty of any kind, express or implied, including but not limited to warranties of merchantability, fitness for a particular purpose, non-infringement, accuracy, reliability, or that it will meet any requirements. Use at your own risk.
EXPERIMENTAL / RESEARCH ONLY: These scripts are personal mathematical experiments. They have not been peer-reviewed, validated on real biological datasets, benchmarked against existing tools, or approved for any applied use (scientific, medical, security, legal, etc.).
NOT FOR PRODUCTION / CRITICAL USE: Do not rely on this code for biosecurity, pathogen attribution, public health decisions, forensic evidence, national security, or any high-stakes application. It may produce incorrect, misleading, or meaningless results on real data.
No Affiliation: This work is independent and unofficial. It has no connection to DARPA, any government agency, or the Bio Attribution Challenge (or any other program). No endorsement is implied or claimed.
Liability: The author(s) disclaim all liability for any damages, losses, injuries, or consequences (direct, indirect, incidental, consequential, special, punitive, etc.) arising from use or misuse of this code, including but not limited to data loss, incorrect conclusions, or harm to persons/property.
License: Unless otherwise stated in individual files, this repository is released under CC0 1.0 Universal (Public Domain Dedication). To the extent possible under law, the author(s) waive all copyright and related rights. You may use, copy, modify, distribute for any purpose without permission. See LICENSE file (or https://creativecommons.org/publicdomain/zero/1.0/) for full text.
Ethical Note: If you adapt or use ideas herein for biological sequence analysis, prioritize open science, validation, peer review, and responsible disclosure. Kindness, transparency, and collaboration in research benefit everyone.

Acknowledgments / Inspiration
Built with mpmath for arbitrary-precision arithmetic. Some concepts draw from number theory, elliptic curves, Liouville numbers, and geometric invariants — purely exploratory.
If this sparks useful ideas or improvements in bioinformatics/math research, feel free to fork and build upon it responsibly.
