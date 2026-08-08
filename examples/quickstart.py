from visualverity.ibs import ibs_scale
from visualverity.nfss import nfss_from_components

print("SSIM 0.45 -> IBS:", ibs_scale("ssim", 0.45))
print("NFSS example:", nfss_from_components(0.72, 0.18, 0.80, 5.1))
