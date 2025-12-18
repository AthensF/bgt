# Knowledge Graph for Blood Glucose Testing NCD (190.20)
# IBM Clais-style representation

# Triple format: (subject, predicate, object)
knowledge_graph = [
    # === SERVICE ENTITY ===
    ("Service_BloodGlucose", "rdf:type", "DiagnosticLabTest"),
    ("Service_BloodGlucose", "serviceName", "Blood Glucose Testing"),
    ("Service_BloodGlucose", "ncdCode", "190.20"),
    ("Service_BloodGlucose", "benefitCategory", "Diagnostic Laboratory Tests"),

    # === RULE BG-1: Stable Non-Hospitalised Patients (<=4/year) ===
    ("Rule_BG1", "rdf:type", "ServiceLimitationRule"),
    ("Rule_BG1", "appliesTo", "Service_BloodGlucose"),
    ("Rule_BG1", "hasMaxUnits", 4),
    ("Rule_BG1", "hasTimePeriod", "1_year"),
    ("Rule_BG1", "requiresCondition", "Condition_BG1_Stable"),
    ("Rule_BG1", "requiresCondition", "Condition_BG1_NonHospitalized"),
    ("Rule_BG1", "requiresCondition", "Condition_BG1_NoHomeMonitoring"),
    ("Rule_BG1", "policySource", "NCD_190.20"),
    ("Rule_BG1", "effectiveDate", "2005-01-01"),

    # Conditions for BG-1
    ("Condition_BG1_Stable", "rdf:type", "PatientStatusCondition"),
    ("Condition_BG1_Stable", "hasStatus", "stable"),

    ("Condition_BG1_NonHospitalized", "rdf:type", "PatientLocationCondition"),
    ("Condition_BG1_NonHospitalized", "hasLocation", "non_hospitalized"),

    ("Condition_BG1_NoHomeMonitoring", "rdf:type", "BehaviorCondition"),
    ("Condition_BG1_NoHomeMonitoring", "homeMonitoring", "unable_or_unwilling"),

    ("Condition_BG1_Diabetic", "rdf:type", "PatientDiagnosis"),
    ("Condition_BG1_Diabetic", "patientIsDiaabetic", "isDiabetic"),

    # === RULE BG-2: Enhanced Frequency for Complex Patients (>=5/year) ===
    ("Rule_BG2", "rdf:type", "ServiceLimitationRule"),
    ("Rule_BG2", "appliesTo", "Service_BloodGlucose"),
    ("Rule_BG2", "hasMinUnits", 5),
    ("Rule_BG2", "hasTimePeriod", "1_year"),
    ("Rule_BG2", "requiresAnyCondition", "ConditionGroup_BG2"),
    ("Rule_BG2", "policySource", "NCD_190.20"),

    # Condition group (OR logic - any of these factors)
    ("ConditionGroup_BG2", "rdf:type", "OrConditionGroup"),
    ("ConditionGroup_BG2", "contains", "Condition_BG2_Age"),
    ("ConditionGroup_BG2", "contains", "Condition_BG2_DiabetesType"),
    ("ConditionGroup_BG2", "contains", "Condition_BG2_PoorControl"),
    ("ConditionGroup_BG2", "contains", "Condition_BG2_Complications"),
    ("ConditionGroup_BG2", "contains", "Condition_BG2_Comorbidities"),

    ("Condition_BG2_Age", "rdf:type", "PatientFactorCondition"),
    ("Condition_BG2_Age", "factor", "age_extremes"),

    ("Condition_BG2_DiabetesType", "rdf:type", "DiagnosisCondition"),
    ("Condition_BG2_DiabetesType", "factor", "diabetes_type"),

    ("Condition_BG2_PoorControl", "rdf:type", "ClinicalCondition"),
    ("Condition_BG2_PoorControl", "factor", "poor_glycemic_control"),

    ("Condition_BG2_Complications", "rdf:type", "ClinicalCondition"),
    ("Condition_BG2_Complications", "factor", "diabetes_complications"),

    ("Condition_BG2_Comorbidities", "rdf:type", "ClinicalCondition"),
    ("Condition_BG2_Comorbidities", "factor", "comorbid_conditions"),

    # === EXAMPLE PATIENT-CLAIM SCENARIOS (both NON-compliant due to conditions) ===
    # Claim 001: <=4 units but patient fails BG1 conditions (not stable)
    ("Patient_001", "rdf:type", "Patient"),
    ("Patient_001", "clinicalStatus", "unstable"),
    ("Patient_001", "hospitalizationStatus", "non_hospitalized"),
    ("Patient_001", "homeMonitoring", "unwilling"),
    ("Patient_001", "submittedClaim", "Claim_001"),

    ("Claim_001", "rdf:type", "Claim"),
    ("Claim_001", "claimDate", "2024-03-15"),
    ("Claim_001", "requestedService", "Service_BloodGlucose"),
    ("Claim_001", "requestedUnits", 4),
    ("Claim_001", "yearToDate", 4),

    # Claim 002: >=5 units but patient fails BG2 (no complex factors)
    ("Patient_002", "rdf:type", "Patient"),
    ("Patient_002", "clinicalStatus", "stable"),
    ("Patient_002", "hospitalizationStatus", "non_hospitalized"),
    ("Patient_002", "homeMonitoring", "unwilling"),
    ("Patient_002", "submittedClaim", "Claim_002"),

    ("Claim_002", "rdf:type", "Claim"),
    ("Claim_002", "claimDate", "2024-06-20"),
    ("Claim_002", "requestedService", "Service_BloodGlucose"),
    ("Claim_002", "requestedUnits", 6),
    ("Claim_002", "yearToDate", 6),
]

# Dictionary-based graph for easier querying
graph_dict = {
    "Rule_BG1": {
        "type": "ServiceLimitationRule",
        "name": "Stable Patient Annual Limit",
        "appliesTo": "Service_BloodGlucose",
        "hasMaxUnits": 4,
        "hasTimePeriod": "1_year",
        "conditions": ["Condition_BG1_Stable", "Condition_BG1_NonHospitalized", "Condition_BG1_NoHomeMonitoring"],
        "logic": "AND",
        "policyText": "In stable, non-hospitalized patients who are unable or unwilling to do home monitoring, it may be reasonable and necessary to measure quantitative blood glucose up to four times annually."
    },
    "Rule_BG2": {
        "type": "ServiceLimitationRule",
        "name": "Enhanced Frequency for Complex Cases",
        "appliesTo": "Service_BloodGlucose",
        "hasMinUnits": 5,
        "hasTimePeriod": "1_year",
        "conditions": ["ConditionGroup_BG2"],
        "logic": "OR",
        "policyText": "Depending upon the age of the patient, type of diabetes, degree of control, complications of diabetes, and other co-morbid conditions, more frequent testing than four times annually may be reasonable and necessary."
    },
    "Service_BloodGlucose": {
        "type": "DiagnosticLabTest",
        "name": "Blood Glucose Testing",
        "ncdCode": "190.20",
        "methods": ["capillary_puncture", "venous_puncture", "arterial_sampling"]
    },
    "Patient_001": {
        "type": "Patient",
        "id": "Patient_001",
        "conditions": [],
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
        "yearToDate": 4,
        "status": "NON_COMPLIANT",
        "violatesRule": "Rule_BG1"
    },
    "Patient_002": {
        "type": "Patient",
        "id": "Patient_002",
        "conditions": ["diabetes_mellitus"],
        "status": "stable",
        "complications": False,
        "claims": ["Claim_002"]
    },
    "Claim_002": {
        "type": "Claim",
        "patient": "Patient_002",
        "service": "Service_BloodGlucose",
        "units": 6,
        "date": "2024-06-20",
        "yearToDate": 6,
        "status": "NON_COMPLIANT",
        "violatesRule": "Rule_BG2"
    }
}

# Query function
def query_graph(entity_id, relationship):
    """Navigate the knowledge graph"""
    if entity_id in graph_dict:
        return graph_dict[entity_id].get(relationship)
    return None

# Compliance checker
def check_bg_claim_compliance(claim_id):
    """Check if a blood glucose claim complies with NCD rules"""
    claim = graph_dict.get(claim_id)
    if not claim:
        return False, "Claim not found"
    
    patient = graph_dict.get(claim["patient"])
    units = claim["units"]

    conditions = patient.get("conditions", [])
    is_diabetic = any(c in conditions for c in ["diabetes_mellitus", "type_1_diabetes", "type_2_diabetes"])

    # Rule selection by requested units
    if units <= 4:
        if not is_diabetic:
            return False, "Rule_BG1 not satisfied: Patient is not diabetic"
        # BG-1 eligibility conditions (AND)
        eligible_bg1 = (
            patient.get("status") == "stable" and
            not patient.get("hospitalized") and
            not patient.get("homeMonitoring")
        )
        if not eligible_bg1:
            return False, "Rule_BG1 not satisfied: Patient conditions not met (stable + non-hospitalised + unable/unwilling home monitoring)"
        return True, f"Rule_BG1 satisfied: Eligible for up to 4 tests/year (requested {units})"

    # units >= 5
    # BG-2 eligibility: any complex factor (OR)
    eligible_bg2 = (
        patient.get("status") == "unstable" or
        patient.get("complications") or
        "type_1_diabetes" in patient.get("conditions", [])
    )
    if not eligible_bg2:
        return False, "Rule_BG2 not satisfied: No complex factors present to justify >4 tests/year"
    return True, f"Rule_BG2 satisfied: Complex patient justified for {units} tests/year"

# Test the graph
print("=== BLOOD GLUCOSE TESTING NCD KNOWLEDGE GRAPH ===\n")

print("Testing Patient_001 (Not diabetic, requesting 4 tests):")
result, msg = check_bg_claim_compliance("Claim_001")
print(f"  Status: {'✗ NON-COMPLIANT' if not result else '✓ COMPLIANT'}")
print(f"  Reason: {msg}\n")

print("Testing Patient_002 (Stable, no complex factors, requesting 6 tests):")
result, msg = check_bg_claim_compliance("Claim_002")
print(f"  Status: {'✗ NON-COMPLIANT' if not result else '✓ COMPLIANT'}")
print(f"  Reason: {msg}\n")

print("=== GRAPH TRAVERSAL EXAMPLES ===")
print(f"Rule BG-1 max units: {query_graph('Rule_BG1', 'hasMaxUnits')}")
print(f"Rule BG-1 policy text: {query_graph('Rule_BG1', 'policyText')}")
print(f"Patient_001 status: {query_graph('Patient_001', 'status')}")
print(f"Service name: {query_graph('Service_BloodGlucose', 'name')}")