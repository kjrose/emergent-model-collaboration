"""Manual browser/API-independent trial controller."""
import argparse
import json
import os
from pathlib import Path
from . import protocol, scoring, tasks


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def save(path,value,new=False):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    if new and path.exists():
        raise FileExistsError(path)
    temp=path.with_name(path.name+".tmp")
    temp.write_text(json.dumps(value,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    os.replace(temp,path)


def lookup(path,identifier):
    return next(row for row in tasks.read_jsonl(path) if row["id"]==identifier)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    g=sub.add_parser("generate")
    g.add_argument("--seed",type=int,required=True)
    g.add_argument("--count",type=int,default=12)
    g.add_argument("--vertices",type=int,default=12)
    g.add_argument("--density",type=float,default=.35)
    g.add_argument("--out",required=True)
    i=sub.add_parser("init-trial")
    i.add_argument("--tasks",required=True)
    i.add_argument("--task",required=True)
    i.add_argument("--condition",choices=protocol.CONDITIONS,required=True)
    i.add_argument("--models",nargs=3,required=True,metavar=("A","B","C"))
    i.add_argument("--synthesizer",required=True)
    i.add_argument("--trial-id",required=True)
    i.add_argument("--out",required=True)
    n=sub.add_parser("next")
    n.add_argument("trial")
    n.add_argument("--prompt-only",action="store_true")
    r=sub.add_parser("record")
    r.add_argument("trial")
    r.add_argument("--step-id",required=True)
    r.add_argument("--response-file",required=True)
    r.add_argument("--metadata-file",required=True,
                   help="JSON recording surface, model/version, settings, timestamps, etc.")
    s=sub.add_parser("score")
    s.add_argument("trial")
    s.add_argument("--keys",required=True)
    args=p.parse_args()
    if args.command=="generate":
        ts,ks=tasks.generate(args.seed,args.count,args.vertices,args.density)
        out=Path(args.out)
        if (out/"tasks.jsonl").exists() or (out/"keys.jsonl").exists():
            p.error("Task or key file already exists; choose a fresh directory")
        tasks.save_jsonl(out/"tasks.jsonl",ts)
        tasks.save_jsonl(out/"keys.jsonl",ks)
        print(f"Wrote {len(ts)} tasks and separate keys to {out}")
    elif args.command=="init-trial":
        t=lookup(args.tasks,args.task)
        save(args.out,protocol.trial(t,args.condition,args.models,args.synthesizer,args.trial_id),new=True)
        print(args.out)
    elif args.command=="next":
        step=protocol.next_step(load(args.trial))
        if step is None:
            print("Trial complete.")
        else:
            print(step["prompt"] if args.prompt_only else json.dumps(step,indent=2,ensure_ascii=False))
    elif args.command=="record":
        t=load(args.trial)
        meta=load(args.metadata_file)
        if not isinstance(meta,dict) or not meta.get("surface") or not meta.get("observed_model"):
            p.error("Metadata must include surface and observed_model (use 'unknown' explicitly)")
        protocol.append_response(t,args.step_id,Path(args.response_file).read_text(encoding="utf-8"),meta)
        save(args.trial,t)
        print(f"Recorded {args.step_id}")
    elif args.command=="score":
        t=load(args.trial)
        print(json.dumps(scoring.score_trial(t,lookup(args.keys,t["task"]["id"])),indent=2))

if __name__=="__main__":
    main()
