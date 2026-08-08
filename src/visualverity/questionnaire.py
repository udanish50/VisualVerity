"""Questionnaire definitions reported in the Visual Verity paper."""

from __future__ import annotations

DEMOGRAPHY = {
    "DQ1G": "What is your Gender?",
    "DQ2G": "What is your age?",
    "DQ3G": "What is your Educational Qualification?",
    "DQ4G": "Experience with AI or Computer-Generated Images",
    "DQ5G": "How often do you view digital images or graphics?",
    "DQ6G": "Do you have experience in graphic design, photography, or a related field?",
    "DQ7G": "What is your country of residence?",
}

PHOTOREALISM = {
    "PQ1R": "The image looks like a photograph of a real scene",
    "PQ2R": "I can easily imagine seeing this image in the real world",
    "PQ3R": "The visual details in this image make it appear realistic",
    "PQ4R": "The textures in the image look natural and real",
    "PQ5R": "The lighting and shadows in the image contribute to its realism",
}

IMAGE_QUALITY = {
    "IQ1G": "The image is clear and sharp",
    "IQ2G": "The colors in the image are vibrant and lifelike",
    "IQ3G": "I am satisfied with the overall quality of this image",
    "IQ4G": "The image has no visible artifacts or distortions",
    "IQ5G": "The resolution of the image meets my expectations",
}

TEXT_IMAGE_ALIGNMENT = {
    "CQ1M": "The image perfectly aligns with the given caption",
    "CQ2M": "The elements in the image correspond to the described scene in the caption",
    "CQ3M": "If I described this image, my caption would closely match the provided one",
    "CQ4M": "The image misses some details mentioned in the caption",
    "CQ5M": "I feel the image is a true representation of the given caption",
}

FULL_CONSTRUCTS = {
    "photorealism": tuple(PHOTOREALISM),
    "image_quality": tuple(IMAGE_QUALITY),
    "text_image_alignment": tuple(TEXT_IMAGE_ALIGNMENT),
}

# The paper reports removing CQ4M and IQ4G because of cross-loadings in the EFA.
VALIDATED_CONSTRUCTS = {
    "photorealism": tuple(PHOTOREALISM),
    "image_quality": ("IQ1G", "IQ2G", "IQ3G", "IQ5G"),
    "text_image_alignment": ("CQ1M", "CQ2M", "CQ3M", "CQ5M"),
}

LIKERT_LABELS = {
    1: "Strongly Disagree",
    2: "Somewhat Disagree",
    3: "Neutral",
    4: "Somewhat Agree",
    5: "Strongly Agree",
}
