import json,unittest
from factory import build,run,validate
from api.agent import dispatch
class StudioTests(unittest.TestCase):
    def test_content_audit(self):
        s=build("content audit")
        r=run(s,"solar solar energy")
        self.assertEqual(len(r["trace"]),4)
        self.assertIn("keywords",r["output"])
        self.assertEqual(r["metrics"]["nodes"],4)
    def test_csv(self):
        data=json.loads(run(build("CSV"),"x,y\n1,2\n3,4")["output"])
        self.assertEqual(data["numeric_statistics"]["x"]["mean"],2)
    def test_bad_csv(self):
        with self.assertRaises(ValueError): run(build("CSV"),"x,x\n1,2")
    def test_checklist(self):
        self.assertEqual(run(build("checklist"),"1. Write\n- Test")["output"],"- [ ] Write\n- [ ] Test")
    def test_redaction(self):
        self.assertIn("[EMAIL]",run(build("redact"),"hello x@example.com")["output"])
    def test_keywords(self):
        self.assertEqual(json.loads(run(build("keywords"),"solar solar energy")["output"])["keywords"][0]["term"],"solar")
    def test_validate_and_evaluate_api(self):
        s=build("count words")
        self.assertEqual(dispatch({"action":"validate","spec":s})["spec"],s)
        self.assertEqual(dispatch({"action":"evaluate","spec":s,"cases":[{"input":"a b","contains":["2"]}]})["passed"],1)
    def test_invalid_import(self):
        with self.assertRaises(ValueError): dispatch({"action":"validate","spec":{"name":"bad"}})
