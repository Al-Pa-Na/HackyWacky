def route_department(symptoms: str) -> str:
    s = symptoms.lower()
    if any(x in s for x in ["chest", "heart", "bp"]):
        return "Cardiology"
    if any(x in s for x in ["headache", "migraine", "seizure"]):
        return "Neurology"
    if any(x in s for x in ["cough", "breath", "lungs"]):
        return "Pulmonology"
    return "General Medicine"
