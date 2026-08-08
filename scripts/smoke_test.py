from visualverity import ibs_scale, nfss_from_components

score = ibs_scale("ssim", 0.45)
assert 0 <= score <= 5
nfss = nfss_from_components(0.7, 0.2, 0.8, 5.0)
assert nfss == nfss
print("VisualVerity smoke test passed.")
