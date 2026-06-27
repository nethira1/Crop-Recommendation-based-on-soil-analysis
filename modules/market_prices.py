crop_prices = {
    "Rice": {
        "market": "Coimbatore Mandi",
        "min_price": 1800,
        "max_price": 2400,
        "avg_price": 2100,
        "trend": "Increasing"
    },
    "Wheat": {
        "market": "Erode Mandi",
        "min_price": 1900,
        "max_price": 2500,
        "avg_price": 2200,
        "trend": "Stable"
    },
    "Maize": {
        "market": "Pollachi Mandi",
        "min_price": 1600,
        "max_price": 2100,
        "avg_price": 1850,
        "trend": "Decreasing"
    }
}

def get_crop_price(crop):
    # Try to get exactly, or fallback to something
    if not crop:
        return None
    return crop_prices.get(crop.title())
