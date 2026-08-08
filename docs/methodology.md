# Methodology map

## Study 1 — Visual Verity questionnaire

The instrument contains demographic questions plus three perceptual constructs:

- Photorealism (`PQ1R`–`PQ5R`)
- Image Quality (`IQ1G`–`IQ5G`)
- Text-Image Alignment (`CQ1M`–`CQ5M`)

The paper reports removing `IQ4G` and `CQ4M` from the validated scales because of cross-loadings during EFA.

## Study 2 — human benchmarking

Camera-captured MS-COCO images are compared with outputs from DALL-E 2, DALL-E 3, GLIDE, and Stable Diffusion. Human ratings are analyzed for realism, quality, and caption alignment.

## Study 3 — computational benchmarking

The paper compares perceptual/image metrics against human scores after IBS scaling. It also reports NFSS, which combines multi-scale SSIM, perceptual distance, color-histogram similarity, image entropy, and a dynamic weight.

The package is intentionally modular: questionnaire scoring, psychometric helpers, IBS, NFSS-from-components, and human-vs-metric comparison can be used independently.
