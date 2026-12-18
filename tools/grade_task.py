"""Offline task acceptance. Consume observations from trusted host code."""
import json
import sys


def grade(contract, runs):
    criteria=contract["criteria"]
    if not isinstance(criteria,list) or not criteria or len(set(criteria))!=len(criteria):
        raise ValueError("Missing or duplicate criteria")
    if not all(isinstance(x,str) and x.strip() for x in criteria):
        raise ValueError("Invalid criterion")
    cap=contract["cap_cents"]
    limit=contract["attempts"]
    if type(cap) is not int or cap<0 or type(limit) is not int or limit<1:
        raise ValueError("Bad limits")
    spent=0
    for i,r in enumerate(runs,1):
        if r["task"]!=contract["task"] or r["attempt"]!=i:
            raise ValueError("Wrong task or replayed attempt")
        if type(r["cents"]) is not int or r["cents"]<0:
            raise ValueError("Invalid charge")
        spent+=r["cents"]
    if spent>cap or len(runs)>limit:
        return "stop"
    evidence=runs[-1]["verified"] if runs else {}
    if all(isinstance(evidence.get(k),str) and evidence[k].strip() for k in criteria):
        return "accepted"
    return "stop" if len(runs)==limit else "needs review"


if __name__=="__main__":
    print(grade(**json.load(sys.stdin)))
