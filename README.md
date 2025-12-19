# Recreating IBM Clais - analysis

## Jan-05-26
### Features - to come
Within Time period
Expand rule types
  - MutuallyExclusive
  - Non-coverage

## Dec-19-25

### Features

1. You can check a claim and run it across a whole gamut of rules (1 claim to many rules).
2. Traces which rule it violated.
3. IBM Clais-style triples + dict format for querying.

### Limitations

- **`graph_dict` is a dict of everything**
  - Claims, patients, rules, etc.
- **`ServiceLimitationRule` only**
- **No support for `within_time_period`**
  - How would you implement that, BR?
- **DQ: conditions are strongly typed**
- **Within `ServiceLimitationRule`, the only “satisfies” clauses are**
  - `claim_units`
  - `patient_conditions`
  - (later) `within_time_period`
  - Other “satisfies”?
- **Other rule types not implemented**
  - MutuallyExclusive
  - Non-coverage

