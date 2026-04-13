"""Modular single-cell pipeline for batch-effect analysis."""

from .batch_correction import (
    run_bbknn_workflow,
    run_harmony_workflow,
    run_no_correction_workflow,
    run_scanorama_workflow,
)
from .metrics import (
    evaluate_methods,
    ilisi_summary_from_embedding,
    metric_asw_batch,
    metric_asw_label,
    metric_clisi,
    metric_graph_connectivity,
    metric_ilisi,
    metric_kbet,
    metric_kbet_per_label,
    plot_batch_fraction,
    plot_ilisi_boxplot,
)
from .models import NormalizationConfig, PipelineConfig, PipelineResult, QCConfig
from .normalization import normalize_batches_separately, preprocess_for_integration, run_basic_scanpy_embedding
from .pipeline import run_pipeline
from .qc import filter_adata

__all__ = [
    "NormalizationConfig",
    "PipelineConfig",
    "PipelineResult",
    "QCConfig",
    "evaluate_methods",
    "filter_adata",
    "ilisi_summary_from_embedding",
    "metric_asw_batch",
    "metric_asw_label",
    "metric_clisi",
    "metric_graph_connectivity",
    "metric_ilisi",
    "metric_kbet",
    "metric_kbet_per_label",
    "normalize_batches_separately",
    "plot_batch_fraction",
    "plot_ilisi_boxplot",
    "preprocess_for_integration",
    "run_basic_scanpy_embedding",
    "run_bbknn_workflow",
    "run_harmony_workflow",
    "run_no_correction_workflow",
    "run_pipeline",
    "run_scanorama_workflow",
]
