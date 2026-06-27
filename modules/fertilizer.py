CROP_FERTILIZER = {
    "rice":        [("Zinc Sulphate","25 kg/ha","Basal")],
    "wheat":       [("SSP","20 kg/ha","Basal")],
    "maize":       [("Sulphur","20 kg/ha","Basal")],
    "cotton":      [("Boron","1 kg/ha","Top Dress")],
    "sugarcane":   [("Magnesium Sulphate","20 kg/ha","Basal")],
    "groundnut":   [("Gypsum","500 kg/ha","Basal")],
}

def recommend_fertilizer(crop, N, P, K):
    recs = []
    if N < 30:
        recs.append({"name":"Urea (46% N)",       "dose":"50 kg/ha", "stage":"Basal",    "status":"Apply Now",  "color":"danger"})
    elif N < 60:
        recs.append({"name":"Urea (46% N)",       "dose":"25 kg/ha", "stage":"Top Dress","status":"Moderate",   "color":"warning"})
    else:
        recs.append({"name":"Urea (46% N)",       "dose":"10 kg/ha", "stage":"Top Dress","status":"Adequate",   "color":"success"})

    if P < 20:
        recs.append({"name":"DAP (18-46-0)",      "dose":"25 kg/ha", "stage":"Basal",    "status":"Apply Now",  "color":"danger"})
    elif P < 40:
        recs.append({"name":"SSP (16% P)",        "dose":"20 kg/ha", "stage":"Basal",    "status":"Moderate",   "color":"warning"})
    else:
        recs.append({"name":"DAP (18-46-0)",      "dose":"10 kg/ha", "stage":"Basal",    "status":"Adequate",   "color":"success"})

    if K < 40:
        recs.append({"name":"MOP (60% K₂O)",      "dose":"30 kg/ha", "stage":"Top Dress","status":"Apply Now",  "color":"danger"})
    elif K < 80:
        recs.append({"name":"MOP (60% K₂O)",      "dose":"15 kg/ha", "stage":"Top Dress","status":"Moderate",   "color":"warning"})
    else:
        recs.append({"name":"SOP (50% K₂O)",      "dose":"10 kg/ha", "stage":"Top Dress","status":"Adequate",   "color":"success"})

    for extra in CROP_FERTILIZER.get(crop.lower(), []):
        recs.append({"name":extra[0],"dose":extra[1],"stage":extra[2],"status":"Recommended","color":"info"})
    return recs
