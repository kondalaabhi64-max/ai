import json
from factory import build,evaluate
SUITE=[("research",[{"input":"Climate","contains":["Climate","unverified"]},{"input":"Energy","contains":["No sources supplied"]}]),("count words",[{"input":"one two three","contains":['"words": 3']},{"input":"","contains":['"words": 0']}]),("summarize",[{"input":"First. Second. Third. Fourth.","contains":["First.","Third."]}])]
if __name__=="__main__":
    results=[{"prompt":p,**evaluate(build(p),cases)} for p,cases in SUITE]
    print(json.dumps({"suite":"offline smoke v1","results":results,"passed":sum(r["passed"] for r in results),"total":sum(r["total"] for r in results),"limitation":"Small deterministic fixtures; no external baselines."},indent=2))
    raise SystemExit(int(any(r["passed"]!=r["total"] for r in results)))
