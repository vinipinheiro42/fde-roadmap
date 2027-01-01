"""WER por distancia de edicao em palavras."""

from __future__ import annotations

import re


def tokens(text: str) -> list[str]:
    cleaned = re.sub(r"[^a-zà-ú0-9 ]", " ", text.lower())
    return [part for part in cleaned.split() if part]


def wer(reference: str, hypothesis: str) -> float:
    ref = tokens(reference)
    hyp = tokens(hypothesis)
    if not ref:
        return 0.0 if not hyp else 1.0
    rows = len(ref) + 1
    cols = len(hyp) + 1
    dp = [[0] * cols for _ in range(rows)]
    for i in range(rows):
        dp[i][0] = i
    for j in range(cols):
        dp[0][j] = j
    for i in range(1, rows):
        for j in range(1, cols):
            cost = 0 if ref[i - 1] == hyp[j - 1] else 1
            dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost)
    return dp[-1][-1] / len(ref)
