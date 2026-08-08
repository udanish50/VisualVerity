# Reproducibility notes

This repository distinguishes **reported publication details** from implementation choices.

## Reported study design

- Visual Verity evaluates photorealism, image quality, and text-image alignment.
- The questionnaire uses five-point Likert responses.
- The EFA was conducted on the first group of 200 participants; CQ4M and IQ4G were removed for cross-loadings.
- The paper reports CFA using PLS-SEM in WarpPLS 8.0 with N=300.
- Study 2 recruited 350 participants through Prolific and used Qualtrics.
- Study 2 used 20 MS-COCO images and corresponding outputs from DALL-E 2, DALL-E 3, GLIDE, and Stable Diffusion.
- Study 3 benchmarks FID, KID, LPIPS, SSIM, MS-SSIM, PSNR, IS, CLIP and BERT, and introduces the composite NFSS analysis.
- Metric scores are mapped to a 0--5 human-readable scale using IBS and compared with human scores by MAD and MAPE.

## Important publication ambiguities preserved transparently

1. **IBS worked-example arithmetic:** the printed interpolation equation for SSIM=0.45 evaluates to 3.60, while the next printed line reports 3.55. The package defaults to the equation (`mode="equation"`) and offers `mode="paper_example"` solely to reproduce the reported 3.55 example.
2. **IBS table gaps:** Table 18 contains small gaps between some metric ranges (for example SSIM 0.2--0.3). The implementation maps a value in such a gap to the nearest *reported* bin rather than inventing a new threshold.
3. **NFSS perceptual term:** Eq. (15) names `D_P` a perceptual distance, while Eq. (19) adds it positively. `nfss_from_components` follows Eq. (19) exactly. No undocumented similarity conversion is applied.
4. **CFA software:** the publication used WarpPLS 8.0. This open-source release does not claim to reproduce proprietary WarpPLS internals. It provides open reliability/KMO/Bartlett helpers and documents the reported CFA values.

## Existing repository data

The published paper explicitly identifies `https://github.com/udanish50/VisualVerity` as the data-and-code location. The update script in this release **does not delete or replace the existing `data/`, `results/`, or `survey/` directories**. It overlays code and documentation onto the existing repository and creates a remote backup branch before updating `main`.
