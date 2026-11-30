"""Matplotlib charts saved to outputs/."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .grading import PASS_MARK


def score_histogram(res, out_dir):
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(res["percentage"], bins=12, color="#3b6ea5", edgecolor="white")
    ax.axvline(PASS_MARK, color="crimson", linestyle="--", label=f"Pass mark ({PASS_MARK})")
    ax.set(title="Score Distribution (Overall %)", xlabel="Percentage", ylabel="Students")
    ax.legend()
    fig.tight_layout()
    fig.savefig(Path(out_dir) / "score_distribution.png", dpi=150)
    plt.close(fig)


def subject_performance(stats, out_dir):
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(stats.index, stats["average"], color="#2a9d8f")
    ax.bar_label(bars, fmt="%.1f")
    ax.set(title="Subject-wise Average Marks", ylabel="Average (out of 100)", ylim=(0, 100))
    ax2 = ax.twinx()
    ax2.plot(stats.index, stats["pass_percent"], "o-", color="#e76f51", label="Pass %")
    ax2.set(ylabel="Pass %", ylim=(0, 105))
    ax2.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(Path(out_dir) / "subject_performance.png", dpi=150)
    plt.close(fig)


def grade_chart(counts, out_dir):
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(counts.index, counts.values, color="#8d6cab")
    ax.bar_label(bars)
    ax.set(title="Grade Distribution (all subjects)", xlabel="Grade", ylabel="Count")
    fig.tight_layout()
    fig.savefig(Path(out_dir) / "grade_distribution.png", dpi=150)
    plt.close(fig)
