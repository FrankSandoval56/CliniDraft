def risk_level(si, plan):
    if si.lower() == "yes" and plan.lower() == "yes":
        return "HIGH RISK"
    elif si.lower() == "no" and plan.lower() == "yes":
        return "HIGH RISK"
    elif si.lower() == "yes" and plan.lower() == "no":
        return "MODERATE RISK"
    else:
        return "LOW RISK"

patients = []

names = ["Frank", "Kate", "Steven"]

for name in names:
    si = input("Does " + name + " have active SI? ")
    plan = input("Do they have a plan? ")
    result = risk_level(si, plan)

    patient = {
        "name": name,
        "si": si,
        "plan": plan,
        "risk": result
    }

    patients.append(patient)

print("\n--- RISK SUMMARY ---")
for p in patients:
    print(p["name"] + " - " + p["risk"])