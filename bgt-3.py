graph_dict = {
    "BG1":{
        "type" : "ServiceLimitationRule",
        "name" : "Diabetic patient annual limit",
        "appliesTo" : "Service_BloodGlucose",
        "hasMaxUnits" : 4,
        "conditions": ["Condition_BG1_Stable", "Condition_BG1_NonHospitalized", "Condition_BG1_NoHomeMonitoring", "Condition_BG1_Diabetic"],
        "logic" : "AND",
        "policyText": "In stable, non-hospitalized patients who are unable or unwilling to do home monitoring, it may be reasonable and necessary to measure quantitative blood glucose up to four times annually."
    },
    "Patient_001": {
        "type": "Patient",
        "id": "Patient_001",
        "conditions": ["Condition_BG1_Stable", "Condition_BG1_NonHospitalized", "Condition_BG1_NoHomeMonitoring"],
        "status": "stable",
        "hospitalized": False,
        "homeMonitoring": False,
        "claims": ["Claim_001"]
    },
    "Claim_001": {
        "type": "Claim",
        "patient": "Patient_001",
        "service": "Service_BloodGlucose",
        "units": 4,
        "date": "2024-03-15",
        "yearToDate": 4

    },
    "Patient_002": {
        "type": "Patient",
        "id": "Patient_002",
        "conditions": ["Condition_BG1_Stable", "Condition_BG1_NonHospitalized", "Condition_BG1_NoHomeMonitoring", "Condition_BG1_Diabetic"],
        "status": "stable",
        "hospitalized": False,
        "homeMonitoring": False,
        "claims": ["Claim_002"]
    },
    "Claim_002": {
        "type": "Claim",
        "patient": "Patient_002",
        "service": "Service_BloodGlucose",
        "units": 6,
        "date": "2024-04-01",
        "yearToDate": 6
    },
    "Service_BloodGlucose": {
        "type": "DiagnosticLabTest",
        "name": "Blood Glucose Testing",
        "ncdCode": "190.20",
        "methods": ["capillary_puncture", "venous_puncture", "arterial_sampling"]
    },
}

def add_trace(trace, src, rel, dst):
    trace.append((src, rel, dst))


def format_trace(claim_id, result, message, trace):
    status = "denied" if not result else "approved"
    lines = [f"{claim_id} {status} because: ", " - " + f"({message})"]
    for (src, rel, dst) in trace:
        lines.append(f" - {src} -> {rel} -> {dst}")
    return "\n".join(lines)


def check_claim(claim_id):
    trace = []
    claim = graph_dict[claim_id]
    patient_id = claim["patient"]
    service_id = claim["service"]
    claim_units = claim["units"]

    patient = graph_dict[patient_id]
    patient_conditions = set(patient["conditions"])

    add_trace(trace, patient_id, "submittedClaim", claim_id)
    add_trace(trace, claim_id, "requestedService", service_id)
    add_trace(trace, claim_id, "requestedUnits", claim_units)

    for entity_id, entity in graph_dict.items():
        if entity.get("type") != "ServiceLimitationRule":
            continue
        if entity.get("appliesTo") != service_id:
            continue

        rule_name = entity.get("name")
        max_units = entity.get("hasMaxUnits")
        rule_conditions = set(entity.get("conditions", []))

        add_trace(trace, service_id, "governedBy", entity_id)
        add_trace(trace, entity_id, "ruleName", rule_name)
        add_trace(trace, entity_id, "hasMaxUnits", max_units)
        add_trace(trace, entity_id, "requiresConditions", sorted(rule_conditions))
        add_trace(trace, patient_id, "hasConditions", sorted(patient_conditions))

        missing_conditions = rule_conditions - patient_conditions
        satisfies_conditions = not missing_conditions
        satsifies_units = claim_units <= max_units

        if not satisfies_conditions:
            add_trace(trace, entity_id, "missingConditions", sorted(missing_conditions))
            return False, f"missing_conditions : {missing_conditions}", trace
        if not satsifies_units:
            add_trace(trace, entity_id, "exceedsMaxUnitsCondition", f"{claim_units} > {max_units}")
            return False, f"claim_units : {claim_units} exceeds max_units : {max_units}", trace

        add_trace(trace, entity_id, "satisfied", True)
        return True, f"Eligible for {max_units} at {entity_id} - {rule_name}", trace

    return False, "No governing rule found for service", trace


result, message, trace = check_claim("Claim_001")
print(format_trace("Claim_001", result, message, trace))

result, message, trace = check_claim("Claim_002")
print(format_trace("Claim_002", result, message, trace))