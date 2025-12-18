graph_dict = {
    "Patient_647":{
        "type": "Patient",
        "age": 15,
        "claims": ["Claim_573"]
    },
    "Claim_573" :{
        "type" : "Claim",
        "patient" : "Patient_647",
        "service" : "Service_82947", #82947 – Glucose; quantitative, blood (most common lab test code)
        "units" : 3,
        "date" : "2025-12-15"
    }
    
    
}

rule_dict = {
    "Rule_R1": {
    "type": "ServiceLimitationRule",
    "appliesTo": "Service_82947",
    "hasMaxUnits": 4    
    },
    "Rule_R2": {
    "type": "eligibility",
    "appliesTo": "Service_82947",
    "ageLimitMin": 18    
    },
}

def query_graph(entity_id, relationship):
    # "navigate the KG"
    if entity_id in graph_dict:
        return graph_dict[entity_id].get(relationship)
    return None

def test_rule(rule, claim):
    ruleRef = rule_dict[rule]
    if ruleRef["type"] == "ServiceLimitationRule":
        units = graph_dict[claim].get('units')
        max_units = rule_dict[rule]. get('hasMaxUnits')
        if (units <= max_units):
            return True, "Compliant"
        return False, "Exceed limit"
    if ruleRef["type"] == "eligibility":
        patient_id = graph_dict[claim].get('patient')
        patientAge = graph_dict[patient_id].get('age')
        ageLimit = rule_dict[rule].get('ageLimitMin')
        if (patientAge > ageLimit):
            return True, "Compliant"
        return False, "Under age limit"
    

# result, message = test_rule('Rule_R1', 'Claim_573')
result, message = test_rule('Rule_R2', 'Claim_573')


# print(f"\nPatient age: {query_graph('Patient_647', 'age')}")
print(f"Claim compliant? {result} - {message}")
