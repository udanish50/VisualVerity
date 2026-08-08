# VisualVerity

[![CI](https://github.com/udanish50/VisualVerity/actions/workflows/ci.yml/badge.svg)](https://github.com/udanish50/VisualVerity/actions/workflows/ci.yml)

Research resources and reproducible analysis utilities for **Visual Verity**, the human-centred framework used in:

> **Towards a unified evaluation framework: integrating human perception and metrics for AI-generated images**  
> Memoona Aziz, Umair Rehman, Muhammad Umair Danish, Syed Ali, Amir Zaib Abbasi  
> *Multimedia Systems* 31, 180 (2025)  
> DOI: `10.1007/s00530-025-01769-7`

The publication itself identifies this repository as the location of supporting data and code.

## What this repository covers

Visual Verity studies three complementary dimensions of AI-generated images:

1. **Photorealism** — how convincingly an image resembles a real photograph.
2. **Image quality** — clarity, colour, artifacts, resolution and overall visual quality.
3. **Text-image alignment** — how faithfully an image represents its caption/prompt.

The software layer adds reproducible utilities for:

- validated questionnaire definitions and construct scoring;
- Cronbach's alpha, KMO and Bartlett diagnostics;
- Interpolative Binning Scale (IBS) transformations;
- Neural Features Similarity Score (NFSS) from reported components;
- MAD and MAPE comparisons between human and computational scores;
- aggregate values reported in the publication;
- tests, CI, examples and reproducibility documentation.

## Existing study materials are preserved

This repository already contained human-study resources (`data/`, `results/`, `survey/`, and related materials). The research-release updater supplied with this project **does not delete those directories**. It creates a remote backup branch before modifying `main` and overlays the software/reproducibility layer onto the repository.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e '.[analysis,dev]'
pytest
```

## Quick examples

```python
from visualverity import ibs_scale, nfss_from_components

print(ibs_scale("ssim", 0.45))
print(nfss_from_components(0.72, 0.18, 0.80, 5.1))
```

CLI:

```bash
visualverity ibs ssim 0.45
visualverity nfss 0.72 0.18 0.80 5.1
```

## Reproducibility caveats

The paper contains a small arithmetic discrepancy in the worked IBS example: the printed equation gives 3.60 for SSIM=0.45, while the next line reports 3.55. This repository documents both rather than silently changing the publication. See [`docs/reproducibility.md`](docs/reproducibility.md).

## Data and privacy

Human-subject data require special handling. The code license does **not** automatically grant rights to reuse the existing participant data or survey documents. See [`docs/data-and-ethics.md`](docs/data-and-ethics.md).

## Citation

See [`CITATION.cff`](CITATION.cff) and [`paper.bib`](paper.bib).

## License

New source code in this research-release overlay is provided under the MIT License in [`LICENSE-CODE`](LICENSE-CODE). Existing study data and survey materials remain subject to their original consent, ethics, and repository terms.
