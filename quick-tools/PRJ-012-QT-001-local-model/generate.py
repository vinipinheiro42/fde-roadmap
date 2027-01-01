"""Chama um modelo local pequeno. O checkpoint e aleatorio: a saida nao serve para atendimento."""

from __future__ import annotations

from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL = "hf-internal-testing/tiny-random-gpt2"


def generate(prompt: str, max_new_tokens: int = 8) -> dict:
    tok = AutoTokenizer.from_pretrained(MODEL)
    model = AutoModelForCausalLM.from_pretrained(MODEL)
    inputs = tok(prompt, return_tensors="pt")
    out = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False)
    text = tok.decode(out[0], skip_special_tokens=True)
    return {
        "model": MODEL,
        "prompt_tokens": int(inputs["input_ids"].shape[-1]),
        "text": text,
        "quality": "checkpoint aleatorio; nao usar como resposta de cliente",
    }
