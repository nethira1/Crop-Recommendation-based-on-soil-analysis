PEST_DATA = {
    "rice": [
        {"name":"Brown Plant Hopper","risk":"High",  "color":"danger", "remedy":"Imidacloprid 17.8 SL @ 125 ml/ha","prevention":"Avoid excess nitrogen; use resistant varieties"},
        {"name":"Blast Disease",     "risk":"Medium","color":"warning","remedy":"Tricyclazole 75 WP @ 0.6 g/L water","prevention":"Maintain field sanitation; avoid water stress"},
        {"name":"Stem Borer",        "risk":"Low",   "color":"success","remedy":"Chlorpyrifos 2.5% dust @ 25 kg/ha","prevention":"Remove and destroy egg masses; monitor weekly"},
        {"name":"Sheath Blight",     "risk":"Medium","color":"warning","remedy":"Hexaconazole 5 EC @ 1 ml/L","prevention":"Reduce plant density; drain field periodically"},
    ],
    "maize": [
        {"name":"Fall Armyworm",    "risk":"High",  "color":"danger", "remedy":"Spinetoram 11.7 SC @ 500 ml/ha","prevention":"Early sowing; use pheromone traps"},
        {"name":"Downy Mildew",     "risk":"Medium","color":"warning","remedy":"Metalaxyl + Mancozeb @ 2.5 g/L","prevention":"Use certified seeds; avoid waterlogging"},
        {"name":"Aphids",           "risk":"Low",   "color":"success","remedy":"Dimethoate 30 EC @ 1 ml/L water","prevention":"Encourage natural predators like ladybirds"},
    ],
    "wheat": [
        {"name":"Yellow Rust",      "risk":"High",  "color":"danger", "remedy":"Propiconazole 25 EC @ 0.1%","prevention":"Timely sowing; use resistant varieties"},
        {"name":"Aphids",           "risk":"Medium","color":"warning","remedy":"Thiamethoxam 25 WG @ 100 g/ha","prevention":"Field monitoring from tillering stage"},
        {"name":"Loose Smut",       "risk":"Low",   "color":"success","remedy":"Seed treat with Carboxin 75 WP","prevention":"Use certified disease-free seed"},
    ],
    "cotton": [
        {"name":"Bollworm",         "risk":"High",  "color":"danger", "remedy":"Indoxacarb 15.8 EC @ 333 ml/ha","prevention":"Pheromone traps; inter-crop with cowpea"},
        {"name":"Whitefly",         "risk":"High",  "color":"danger", "remedy":"Acetamiprid 20 SP @ 100 g/ha","prevention":"Remove infected plant parts; use yellow sticky traps"},
        {"name":"Leaf Curl Virus",  "risk":"Medium","color":"warning","remedy":"Control whitefly vector immediately","prevention":"Uproot and destroy infected plants early"},
    ],
    "groundnut": [
        {"name":"Leaf Miner",       "risk":"High",  "color":"danger", "remedy":"Quinalphos 25 EC @ 1.5 ml/L","prevention":"Deep summer ploughing"},
        {"name":"Late Leaf Spot",   "risk":"Medium","color":"warning","remedy":"Chlorothalonil 75 WP @ 2 g/L","prevention":"Crop rotation; avoid overhead irrigation"},
        {"name":"Aphids",           "risk":"Low",   "color":"success","remedy":"Malathion 50 EC @ 1 ml/L","prevention":"Monitor from vegetative stage"},
    ],
    "sugarcane": [
        {"name":"Top Shoot Borer",  "risk":"High",  "color":"danger", "remedy":"Chlorpyrifos 20 EC @ 2 ml/L","prevention":"Remove and destroy affected shoots"},
        {"name":"Red Rot",          "risk":"Medium","color":"warning","remedy":"No chemical cure — rogue plants","prevention":"Use resistant varieties; treat setts before planting"},
        {"name":"Scale Insect",     "risk":"Low",   "color":"success","remedy":"Malathion 50 EC spray","prevention":"Maintain field hygiene; remove dry leaves"},
    ],
}

# Default fallback for unknown crops
PEST_DATA["default"] = PEST_DATA["rice"]
