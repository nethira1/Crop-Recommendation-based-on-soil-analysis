from modules.agri_knowledge import get_rule_based_advice

def intent_router(user_message):
    msg = user_message.lower()
    if "crop" in msg or "grow" in msg or "plant" in msg:
        return "crop_prediction"
    elif "disease" in msg or "sick" in msg or "yellow" in msg or "spot" in msg:
        return "disease_query"
    elif "fertilizer" in msg or "urea" in msg or "nutrient" in msg:
        return "fertilizer_query"
    elif "irrigate" in msg or "water" in msg:
        return "irrigation_query"
    elif "weather" in msg or "rain" in msg or "temperature" in msg:
        return "weather_query"
    elif "market" in msg or "price" in msg or "sell" in msg:
        return "market_query"
    else:
        return "general_query"

def get_chat_response(user_message, crop_context=None, weather_context=None):
    """
    Hybrid AI engine.
    Routes to specific modules or falls back to an LLM/Rule-based response.
    """
    intent = intent_router(user_message)
    
    if intent == "crop_prediction":
        return f"Based on our models, you should check out the Crop Prediction module. Currently considering: {crop_context or 'Unknown'}."
    elif intent == "disease_query":
        return "Please upload an image of the leaf to our Disease Detection module so I can analyze it accurately."
    elif intent == "weather_query":
        return f"Check the Weather Advisory page. Recent context: {weather_context or 'No data yet'}."
    elif intent == "market_query":
        return f"You can check live prices in the Market Prices module for {crop_context or 'your crop'}."
    elif intent in ["fertilizer_query", "irrigation_query"]:
        # Fallback to rule base
        return get_rule_based_advice(intent.split('_')[0])
    else:
        return "I am your Farmer AI Assistant. You can ask me about crops, weather, diseases, fertilizers, or market prices!"
