CROP_DATA = {
    "rice":       {"yield_per_ha": 6.2, "price_per_quintal": 2183, "cost_per_ha": 40000},
    "maize":      {"yield_per_ha": 5.8, "price_per_quintal": 1962, "cost_per_ha": 28000},
    "wheat":      {"yield_per_ha": 4.5, "price_per_quintal": 2275, "cost_per_ha": 32000},
    "cotton":     {"yield_per_ha": 2.0, "price_per_quintal": 6620, "cost_per_ha": 55000},
    "groundnut":  {"yield_per_ha": 2.5, "price_per_quintal": 5850, "cost_per_ha": 48000},
    "sugarcane":  {"yield_per_ha":70.0, "price_per_quintal":  340, "cost_per_ha": 90000},
    "jute":       {"yield_per_ha": 2.8, "price_per_quintal": 4225, "cost_per_ha": 35000},
    "coffee":     {"yield_per_ha": 1.5, "price_per_quintal":18000, "cost_per_ha":120000},
    "mungbean":   {"yield_per_ha": 1.2, "price_per_quintal": 7755, "cost_per_ha": 22000},
    "blackgram":  {"yield_per_ha": 1.0, "price_per_quintal": 6950, "cost_per_ha": 20000},
    "lentil":     {"yield_per_ha": 1.5, "price_per_quintal": 5500, "cost_per_ha": 18000},
    "pomegranate":{"yield_per_ha":10.0, "price_per_quintal": 8000, "cost_per_ha": 80000},
    "banana":     {"yield_per_ha":30.0, "price_per_quintal": 2000, "cost_per_ha": 60000},
    "mango":      {"yield_per_ha": 8.0, "price_per_quintal": 5000, "cost_per_ha": 50000},
    "grapes":     {"yield_per_ha":15.0, "price_per_quintal": 6000, "cost_per_ha": 70000},
    "watermelon": {"yield_per_ha":25.0, "price_per_quintal":  800, "cost_per_ha": 25000},
    "muskmelon":  {"yield_per_ha":18.0, "price_per_quintal": 1200, "cost_per_ha": 20000},
    "apple":      {"yield_per_ha":12.0, "price_per_quintal": 7000, "cost_per_ha":100000},
    "orange":     {"yield_per_ha":10.0, "price_per_quintal": 4000, "cost_per_ha": 40000},
    "papaya":     {"yield_per_ha":40.0, "price_per_quintal": 1500, "cost_per_ha": 45000},
    "coconut":    {"yield_per_ha": 9.0, "price_per_quintal":25000, "cost_per_ha": 30000},
    "mothbeans":  {"yield_per_ha": 0.8, "price_per_quintal": 5500, "cost_per_ha": 12000},
    "pigeonpeas": {"yield_per_ha": 1.3, "price_per_quintal": 6300, "cost_per_ha": 18000},
    "kidneybeans":{"yield_per_ha": 1.5, "price_per_quintal": 8000, "cost_per_ha": 22000},
    "chickpea":   {"yield_per_ha": 1.8, "price_per_quintal": 5440, "cost_per_ha": 20000},
}

def calculate_profit(crop_name, land_acres):
    crop = CROP_DATA.get(crop_name.lower())
    if not crop:
        return None
    ha = land_acres * 0.4047
    yield_q = crop["yield_per_ha"] * ha * 10      # tonnes→quintals
    revenue = yield_q * crop["price_per_quintal"]
    cost    = crop["cost_per_ha"] * ha
    profit  = revenue - cost
    return {
        "crop":      crop_name.title(),
        "acres":     land_acres,
        "ha":        round(ha, 2),
        "yield_q":   round(yield_q, 1),
        "revenue":   round(revenue),
        "cost":      round(cost),
        "profit":    round(profit),
        "roi":       round((profit/cost)*100, 1) if cost else 0
    }
