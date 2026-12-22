import csv, re, sys
from collections import Counter
EMAIL=re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def validate_rows(rows):
    issues=[]; seen=set()
    for i,row in enumerate(rows, start=2):
        for field in ("customer_id","name","email","status"):
            if not (row.get(field) or "").strip(): issues.append(f"Row {i}: missing {field}")
        email=(row.get("email") or "").strip()
        if email and not EMAIL.match(email): issues.append(f"Row {i}: invalid email")
        cid=(row.get("customer_id") or "").strip()
        if cid in seen: issues.append(f"Row {i}: duplicate customer_id {cid}")
        seen.add(cid)
    return issues

def readiness_score(checks):
    weights={"data":30,"access":20,"stakeholders":20,"testing":20,"rollback":10}
    return sum(weights[k] for k,v in checks.items() if v and k in weights)

def value_estimate(users, minutes_saved_per_week, weeks=52):
    hours=users*minutes_saved_per_week*weeks/60
    return round(hours,1)

def runbook(customer, score, issues):
    risk="Low" if score>=80 and not issues else "Medium" if score>=60 else "High"
    return f"""# Go-live runbook: {customer}
Readiness score: {score}/100
Risk: {risk}
Data issues: {len(issues)}

## Before go-live
- Confirm stakeholder owner and success metric
- Validate production data sample
- Confirm access, security review and support route
- Test rollback

## Go-live
- Deploy to pilot users first
- Monitor errors, latency and user feedback
- Hold daily customer check-in

## Rollback
- Stop new traffic, restore previous version, communicate impact and next update time
"""

def main(path):
    with open(path, newline="", encoding="utf-8") as f: rows=list(csv.DictReader(f))
    issues=validate_rows(rows)
    score=readiness_score({"data":not issues,"access":True,"stakeholders":True,"testing":True,"rollback":False})
    print(runbook("Sample Customer", score, issues))
    print("Issues:", issues or "none")
    print("Estimated hours saved/year:", value_estimate(25,30))
if __name__=="__main__":
    main(sys.argv[1] if len(sys.argv)>1 else "examples/customer.csv")
