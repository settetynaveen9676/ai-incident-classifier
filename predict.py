import joblib
import json

category_model = joblib.load("category_model.pkl")
priority_model = joblib.load("priority_model.pkl")

resolutions = {
    "Network": "Check network connectivity and DNS settings.",
    "Software": "Inspect application logs and restart the service.",
    "Hardware": "Inspect hardware components and run diagnostics.",
    "Security": "Review security logs and investigate the alert.",
    "Database": "Check database connectivity and query logs."
}

def predict_incident(incident):
    if not isinstance(incident, str) or not incident.strip():
        raise ValueError("Incident description is required")

    category = category_model.predict([incident])[0]
    priority = priority_model.predict([incident])[0]

    confidence = max(
        category_model.predict_proba([incident])[0]
    )

    return {
        "incident": incident,
        "category": category,
        "priority": priority,
        "confidence": round(float(confidence), 2),
        "recommended_action": resolutions[category]
    }

if __name__ == "__main__":
    incident = input("Enter incident description: ")
    result = predict_incident(incident)
    print(json.dumps(result, indent=4))