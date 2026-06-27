"""
Hardcoded rule-based agriculture knowledge for the chatbot fallback.
"""

KNOWLEDGE_BASE = {
    "fertilizer": "For nitrogen deficiency, use Urea. For phosphorus, use DAP. Always test soil before applying.",
    "irrigation": "Water crops deeply but less frequently to encourage deep root growth. Avoid waterlogging.",
    "general": "Rotate crops every season to maintain soil health. Use organic compost when possible."
}

def get_rule_based_advice(intent):
    return KNOWLEDGE_BASE.get(intent, "I can help with crop prediction, weather, diseases, and market prices.")
