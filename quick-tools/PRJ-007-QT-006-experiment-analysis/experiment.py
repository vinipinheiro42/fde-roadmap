"""Compara duas versoes com diferenca de proporcao e leitura Beta simples."""

from __future__ import annotations


def frequentist(success_a: int, n_a: int, success_b: int, n_b: int) -> dict:
    rate_a = success_a / n_a
    rate_b = success_b / n_b
    return {"rate_a": round(rate_a, 4), "rate_b": round(rate_b, 4), "delta": round(rate_b - rate_a, 4)}


def bayesian_mean(success: int, n: int, alpha: float = 1.0, beta: float = 1.0) -> float:
    return round((success + alpha) / (n + alpha + beta), 4)
