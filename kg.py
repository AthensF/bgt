





graph_dict = {
    "Rule_R1":{
        "type": "ServiceLimitationRule",
        "appliesTo" : "Service_82947",
        "hasMaxUnits" : 1,
        "hasTimePeriod" : "6_months",
        "conditions" : ["Condition_1"]
    },
    "Condition_1":{
        "type" : "AgeCondtion",
        "hasMaxAge": 21
    },
    "Service_82947":{
        "type" : "BloodGlucoseTest",
        "name" : "PeriodicBloodGlucoseTesting",
        "code" : "82947"
    },
    "Patient_647": {
        "type": "Patient",
        "age": 15,
        "claims": ["Claim_456"]
    },
    "Claim_456": {
        "type": "Claim",
        "patient": "Patient_647",
        "service": "Service_82947",
        "units": 2,
        "date": "2025-12-15"
    }
}

def query_graph(entity, relationship):
    if entity in graph_dict:
        return graph_dict[entity].get(relationship)        
    return None

def check_claim_via_graph(claim_id):
    trace = []
    claim = graph_dict[claim_id]
    service_id = claim['service']    
    patient_id = claim['patient']
    add_trace(trace, patient_id, "submittedClaim", claim_id)
    add_trace(trace, claim_id, "requestedService", service_id)


    #find rules, lops through graph
    for entity_id, entity in graph_dict.items():
        if entity["type"] == "ServiceLimitationRule":
            if entity['appliesTo'] == service_id: #check applies to service
                add_trace(trace, service_id, "governedBy", entity_id)
                add_trace(trace, entity_id, "hasMaxUnits", entity.get("hasMaxUnits"))
                add_trace(trace, claim_id, "requestedUnits", claim.get("units"))
                max_units =  entity['hasMaxUnits']
                claim_units = claim["units"]
                if claim_units > max_units:
                    add_trace(trace, entity_id, "exceedsMaxUnitscondition", f"{max_units} > {claim_units}")
                    return False, f"violates {entity_id}: max : {max_units}, claim : {claim_units}", trace
    return True, "Compliant", trace

def add_trace(trace, src, rel, dst):
    trace.append((src, rel, dst))

def format_trace(claim_id, result, message, trace):
    status = "denied" if not result else "approved"
    lines = [f"{claim_id } {status} because: ", " - " + f"({message})"]
    for (src, rel, dst) in trace:
        lines.append(f" - {src} -> {rel} -> {dst}")
    return "\n".join(lines)


test = query_graph("Claim_456", "patient")
# print(test)

result, message, trace = check_claim_via_graph("Claim_456")
print(format_trace("Claim_456", result, message, trace))

# print(f"Graph says: {result} - {message}")
