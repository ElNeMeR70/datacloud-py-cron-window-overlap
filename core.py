"""datacloud-py-cron-window-overlap — Detects scheduling collisions across batch ETL cron intervals."""
def gcd(a, b):
    while b: a, b = b, a % b
    return a
def lcm_collision_minutes(step_a, step_b):
    return abs(step_a * step_b) // gcd(step_a, step_b)
