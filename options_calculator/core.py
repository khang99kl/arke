"""Black-Scholes pricing with greeks, plus a Cox-Ross-Rubinstein binomial tree."""
import math

def _norm_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))

def _norm_pdf(x):
    return math.exp(-0.5 * x * x) / math.sqrt(2.0 * math.pi)

def black_scholes(kind, S, K, T, r, sigma):
    if T <= 0 or sigma <= 0:
        return max(0.0, S - K) if kind == "call" else max(0.0, K - S)
    d1 = (math.log(S / K) + (r + 0.5 * sigma * sigma) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    if kind == "call":
        price = S * _norm_cdf(d1) - K * math.exp(-r * T) * _norm_cdf(d2)
        delta = _norm_cdf(d1)
        theta = -(S * _norm_pdf(d1) * sigma) / (2 * math.sqrt(T)) - r * K * math.exp(-r * T) * _norm_cdf(d2)
    else:
        price = K * math.exp(-r * T) * _norm_cdf(-d2) - S * _norm_cdf(-d1)
        delta = _norm_cdf(d1) - 1.0
        theta = -(S * _norm_pdf(d1) * sigma) / (2 * math.sqrt(T)) + r * K * math.exp(-r * T) * _norm_cdf(-d2)
    gamma = _norm_pdf(d1) / (S * sigma * math.sqrt(T))
    vega = S * _norm_pdf(d1) * math.sqrt(T)
    return {"price": round(price, 4), "delta": round(delta, 4), "gamma": round(gamma, 4),
            "vega": round(vega, 4), "theta": round(theta / 365.0, 4)}

def binomial(kind, S, K, T, r, sigma, steps=100):
    dt = T / steps
    u = math.exp(sigma * math.sqrt(dt))
    d = 1.0 / u
    p = (math.exp(r * dt) - d) / (u - d)
    disc = math.exp(-r * dt)
    vals = [max(0.0, (S * u ** (steps - i) * d ** i) - K) if kind == "call"
            else max(0.0, K - S * u ** (steps - i) * d ** i) for i in range(steps + 1)]
    for s in range(steps - 1, -1, -1):
        vals = [disc * (p * vals[i] + (1 - p) * vals[i + 1]) for i in range(s + 1)]
    return round(vals[0], 4)
