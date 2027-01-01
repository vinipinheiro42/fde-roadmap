"""Experimento A/B sintetico com CUPED e posterior bayesiana."""

from __future__ import annotations

import numpy as np
from numpyro.infer import MCMC, NUTS
import numpyro
import numpyro.distributions as dist
import jax.numpy as jnp


def generate(n: int = 800, seed: int = 7) -> dict:
    rng = np.random.default_rng(seed)
    pre = rng.normal(100, 15, n)
    treated = rng.integers(0, 2, n)
    noise = rng.normal(0, 8, n)
    post = 0.6 * pre + 40 + treated * 4.0 + noise
    return {"pre": pre, "post": post, "treated": treated}


def cuped(pre: np.ndarray, post: np.ndarray) -> np.ndarray:
    theta = np.cov(post, pre, ddof=1)[0, 1] / np.var(pre, ddof=1)
    return post - theta * (pre - pre.mean())


def _model(y, treated):
    mu_c = numpyro.sample("mu_c", dist.Normal(100.0, 20.0))
    lift = numpyro.sample("lift", dist.Normal(0.0, 10.0))
    sigma = numpyro.sample("sigma", dist.HalfNormal(20.0))
    mu = mu_c + lift * treated
    numpyro.sample("obs", dist.Normal(mu, sigma), obs=y)


def bayes_lift(y: np.ndarray, treated: np.ndarray, seed: int = 7) -> dict:
    mcmc = MCMC(NUTS(_model), num_warmup=300, num_samples=300, progress_bar=False)
    mcmc.run(jax_seed(seed), y=jnp.asarray(y), treated=jnp.asarray(treated))
    lift = np.asarray(mcmc.get_samples()["lift"])
    return {
        "lift_mean": float(lift.mean()),
        "p_lift_positive": float((lift > 0).mean()),
        "ci90": [float(np.quantile(lift, 0.05)), float(np.quantile(lift, 0.95))],
    }


def jax_seed(seed: int):
    import jax

    return jax.random.PRNGKey(seed)


def decide(prob: float, ci90: list[float]) -> str:
    if prob >= 0.95 and ci90[0] > 0:
        return "seguir"
    return "segurar"
