disease_data = {
    "Brown Spot": {
        "severity": "Medium",
        "treatment": "Apply fungicide and maintain field drainage"
    },
    "Leaf Blast": {
        "severity": "High",
        "treatment": "Use tricyclazole spray and ensure proper spacing"
    },
    "Healthy": {
        "severity": "None",
        "treatment": "No treatment needed. Keep up the good work!"
    }
}

def get_disease_info(disease_name):
    return disease_data.get(disease_name, {
        "severity": "Unknown",
        "treatment": "Consult a local agricultural expert."
    })
