"""Local vs cloud cost for a small eval run.

These are estimates, not quotes. Cloud price below is an example
rate — replace it with your provider's actual rate before deciding.
"""
EXAMPLE_CLOUD_USD_PER_1K_TOKENS = 0.005  # example only
LOCAL_ELECTRICITY_USD_PER_HOUR = 0.05  # example only, small CPU box


def estimate_cost(num_prompts=10, avg_tokens_per_prompt=100, avg_latency_s=0.5):
    total_tokens = num_prompts * avg_tokens_per_prompt
    cloud_usd = total_tokens / 1000 * EXAMPLE_CLOUD_USD_PER_1K_TOKENS
    hours = (num_prompts * avg_latency_s) / 3600
    local_usd = hours * LOCAL_ELECTRICITY_USD_PER_HOUR
    return {
        "prompts": num_prompts,
        "total_tokens": total_tokens,
        "cloud_usd_estimate": round(cloud_usd, 4),
        "local_usd_estimate": round(local_usd, 4),
        "note": "Estimates only. Cloud rate is an example; local cost is electricity only, hardware not included.",
    }
