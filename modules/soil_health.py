def calculate_health_score(N, P, K, pH, humidity, rainfall):
    score = 0
    score += 20 if 20 <= N <= 100 else (10 if N > 0 else 0)
    score += 20 if 10 <= P <= 60  else (10 if P > 0 else 0)
    score += 20 if 10 <= K <= 200 else (10 if K > 0 else 0)
    score += 20 if 5.5 <= pH <= 7.5 else (10 if 4.5 <= pH <= 8.5 else 0)
    score += 10 if 30 <= humidity <= 80 else 5
    score += 10 if 50 <= rainfall <= 300 else 5
    return min(score, 100)

def get_status(val, low, high):
    if val < low:  return "Low"
    if val > high: return "High"
    return "Normal"

def get_bar_width(val, max_val):
    return min(int((val / max_val) * 100), 100)
