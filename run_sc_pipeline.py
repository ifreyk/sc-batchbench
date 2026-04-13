#!/usr/bin/env python3
from __future__ import annotations
"""CLI entry point for running batch-correction benchmark on a .h5ad file."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import scanpy as sc

from sc_pipeline.metrics import plot_batch_fraction
from sc_pipeline.normalization import NormalizationConfig
from sc_pipeline.pipeline import PipelineConfig, run_pipeline
from sc_pipeline.qc import QCConfig


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the pipeline runner."""
    p = argparse.ArgumentParser(
        description="Modular single-cell batch-correction pipeline."
    )
    p.add_argument("--input-h5ad", type=Path, required=True, help="Path to input .h5ad")
    p.add_argument("--output-dir", type=Path, required=True, help="Directory for output files")
    p.add_argument("--batch-key", type=str, default="batch", help="Batch column in adata.obs")
    p.add_argument(
        "--methods",
        type=str,
        default="no_correction,bbknn,harmony,scanorama",
        help="Comma-separated batch-correction methods.",
    )
    p.add_argument(
        "--metrics",
        type=str,
        default="ilisi,asw_batch",
        help="Comma-separated builtin metrics.",
    )
    p.add_argument(
        "--qc-per-batch",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Run QC independently per batch.",
    )
    p.add_argument(
        "--no-save-intermediate",
        action="store_true",
        help="Do not save intermediate per-method .h5ad files.",
    )
    return p.parse_args()


def main() -> None:
    """Run pipeline from CLI and save all requested artifacts."""
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    adata = sc.read(args.input_h5ad)
    pipeline_cfg = PipelineConfig(
        batch_key=args.batch_key,
        run_qc_per_batch=args.qc_per_batch,
        methods=tuple(x.strip() for x in args.methods.split(",") if x.strip()),
        metrics=tuple(x.strip() for x in args.metrics.split(",") if x.strip()),
        save_intermediate=not args.no_save_intermediate,
    )
    norm_cfg = NormalizationConfig(batch_key=args.batch_key)
    result = run_pipeline(
        adata=adata,
        cfg=pipeline_cfg,
        qc_cfg=QCConfig(),
        norm_cfg=norm_cfg,
    )

    result.adata_qc.write_h5ad(args.output_dir / "adata_qc.h5ad")
    if pipeline_cfg.save_intermediate:
        for method, corrected in result.corrected.items():
            corrected.write_h5ad(args.output_dir / f"adata_{method}.h5ad")
            plot_batch_fraction(corrected, batch_key=args.batch_key)
            plt.savefig(args.output_dir / f"batch_fraction_{method}.png", dpi=150)
            plt.close()

    result.metrics_table.to_csv(args.output_dir / "metrics_summary.csv", index=False)
    print(result.metrics_table.to_string(index=False))
    print(f"Done. Results saved to: {args.output_dir}")


if __name__ == "__main__":
    main()
