import json,unittest
from factory import build,run,validate,Model,optimize,node,catalog
from api.agent import dispatch
from unittest.mock import patch
class FactoryTests(unittest.TestCase):
    def test_research(self):
        self.assertIn("unverified",run(build("research"),"Solar")["output"])
    def test_count(self):
        self.assertEqual(json.loads(run(build("count words"),"one two")["output"])["words"],2)
    def test_summary(self):
        self.assertNotIn("Four.",run(build("summarize"),"One. Two. Three. Four.")["output"])
    def test_network_gate(self):
        self.assertNotIn("crossref_search",catalog())
        with self.assertRaises(ValueError): validate(build("research",network=True))
    def test_tool_gate(self):
        s=build("research");s["nodes"][0]["action"]="shell"
        with self.assertRaises(ValueError): validate(s)
    def test_cycle(self):
        s=build("research");s["nodes"][0]["depends_on"]=["draft"]
        with self.assertRaises(ValueError): validate(s)
    def test_unused_node(self):
        s=build("research");s["output"]="collect"
        with self.assertRaises(ValueError): validate(s)
    def test_model_and_budget(self):
        s={"name":"Tutor","objective":"Explain","nodes":[node("plan","Planner","plan",kind="llm"),node("write","Writer","explain",["plan"],"llm")],"output":"write"}
        m=Model(3,lambda sys,u:json.dumps(s) if "Create a JSON" in sys else "Answer: "+u)
        self.assertIn("Gravity",run(build("tutor",m),"Gravity",m)["output"])
        with self.assertRaises(ValueError): m("x","y")
    def test_fan_in(self):
        s={"name":"Merge","objective":"Combine","nodes":[node("a","Counter","word_count"),node("b","Summary","summarize"),node("c","Writer","merge",["a","b"],"llm")],"output":"c"}
        self.assertEqual(set(json.loads(run(s,"one two",Model(1,lambda s,u:u))["output"])),{"a","b"})
    def test_optimize(self):
        self.assertEqual(optimize("count words",[{"input":"one two","contains":["2"]}])["status"],"passed")
        self.assertEqual(optimize("count words",[{"input":"one two","contains":["absent"]}])["status"],"needs_review")
    def test_repair(self):
        choices=iter([json.dumps(build("summarize")),json.dumps(build("count words"))])
        result=optimize("count words",[{"input":"one two","contains":['"words": 2']}],Model(2,lambda s,u:next(choices)))
        self.assertEqual(result["best"]["spec"]["name"],"WordCounter")
    def test_auth(self):
        with patch.dict("os.environ",{"AGENTGENESIS_ACCESS_TOKEN":"secret"}):
            with self.assertRaises(PermissionError): dispatch({"action":"build","prompt":"research","network":True})
            self.assertEqual(dispatch({"action":"build","prompt":"research","network":True},"secret")["spec"]["nodes"][0]["action"],"crossref_search")
    def test_dispatch(self):
        s=dispatch({"action":"build","prompt":"count words"})["spec"]
        self.assertEqual(json.loads(dispatch({"action":"run","spec":s,"input":"a b"})["output"])["words"],2)
    def test_invalid_case(self):
        with self.assertRaises(ValueError): optimize("research",[{"input":"x","contains":[]}])
