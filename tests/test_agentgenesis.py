import json
import unittest
from agentgenesis import build, execute, validate

class AgentTests(unittest.TestCase):
    def test_offline_research(self):
        spec = build("Create a research agent", offline=True)
        data = json.dumps({"topic": "Solar", "sources": [{"title": "Example", "url": "https://example.com", "excerpt": "Example evidence"}]})
        report = execute(spec, data, offline=True)
        self.assertIn("Example evidence", report)
        self.assertIn("unverified", report)

    def test_no_sources(self):
        self.assertIn("No sources supplied", execute(build("research", True), "Solar", True))

    def test_unknown_tool(self):
        with self.assertRaises(ValueError):
            validate({"name": "bad", "objective": "bad", "steps": [{"kind": "tool", "tool": "shell"}]})

    def test_step_limit(self):
        with self.assertRaises(ValueError):
            validate({"name": "bad", "objective": "bad", "steps": [{"kind": "tool", "tool": "word_count"}] * 9})

    def test_model_generation_and_run(self):
        fake_spec = {"name": "Tutor", "objective": "Explain topics", "steps": [{"kind": "llm", "instruction": "Explain"}]}
        spec = build("Make a tutor", model=lambda s, u: json.dumps(fake_spec))
        self.assertEqual(execute(spec, "Gravity", model=lambda s, u: "Explanation: " + u), "Explanation: Gravity")
        with self.assertRaises(ValueError):
            execute(spec, "Gravity", offline=True)

    def test_invalid_sources(self):
        with self.assertRaises(ValueError):
            execute(build("research", True), '{"topic":"x","sources":[{}]}', True)

    def test_input_limit(self):
        with self.assertRaises(ValueError):
            execute(build("research", True), "x" * 24001, True)

    def test_nonresearch_offline(self):
        with self.assertRaises(ValueError):
            build("Make a tutor", True)

if __name__ == "__main__":
    unittest.main()
