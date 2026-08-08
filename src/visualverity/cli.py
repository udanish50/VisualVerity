"""Command-line interface for core VisualVerity utilities."""

from __future__ import annotations

import argparse
import json

from .ibs import ibs_scale, likert_category
from .nfss import nfss_from_components


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="visualverity")
    sub = parser.add_subparsers(dest="command", required=True)

    ibs = sub.add_parser("ibs", help="Scale one metric value with IBS")
    ibs.add_argument("metric")
    ibs.add_argument("value", type=float)
    ibs.add_argument("--mode", choices=["equation", "paper_example"], default="equation")

    nfss = sub.add_parser("nfss", help="Compute NFSS from reported components")
    nfss.add_argument("ssim_ms", type=float)
    nfss.add_argument("perceptual_distance", type=float)
    nfss.add_argument("histogram_similarity", type=float)
    nfss.add_argument("entropy", type=float)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "ibs":
        score = ibs_scale(args.metric, args.value, mode=args.mode)
        print(json.dumps({"score": score, "category": likert_category(score)}, indent=2))
    elif args.command == "nfss":
        score = nfss_from_components(
            args.ssim_ms,
            args.perceptual_distance,
            args.histogram_similarity,
            args.entropy,
        )
        print(json.dumps({"nfss": score}, indent=2))


if __name__ == "__main__":
    main()
