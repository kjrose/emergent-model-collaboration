"""Objective scoring. Strict JSON; no LLM-as-judge for the pilot."""
import json
import re


def score_response(task, key, response):
    if task["id"] != key["id"]:
        raise ValueError("Answer key does not match task")
    text=response.strip()
    fenced=re.fullmatch(r"```(?:json)?\s*(.*?)\s*```",text,flags=re.I|re.S)
    if fenced:
        text=fenced.group(1)
    try:
        data=json.loads(text)
        vertices=data["vertices"]
        if not isinstance(vertices,list) or any(not isinstance(v,str) for v in vertices):
            raise ValueError("Expected string array")
        if len(vertices)!=len(set(vertices)):
            raise ValueError("Duplicate vertices")
        chosen=set(vertices)
        if not chosen <= set(task["vertices"]):
            raise ValueError("Unknown vertex")
        if any(a in chosen and b in chosen for a,b in task["edges"]):
            return {"valid":False,"optimal":False,"size":len(chosen),
                    "reason":"Contains adjacent vertices"}
        return {"valid":True,"optimal":len(chosen)==key["optimal_size"],
                "size":len(chosen),"optimal_size":key["optimal_size"]}
    except (ValueError,TypeError,KeyError,json.JSONDecodeError) as ex:
        return {"valid":False,"optimal":False,"reason":str(ex)}


def score_trial(record,key):
    results=[]
    for step in record["steps"]:
        score=score_response(record["task"],key,step["response"])
        results.append({"step_id":step["step_id"],"agent":step["agent"],
                        "round":step["round"],**score})
    return {"trial_id":record["trial_id"],"task_id":record["task"]["id"],
            "condition":record["condition"],"complete":len(results)==7,
            "steps":results}
