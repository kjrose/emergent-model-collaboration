import json
import unittest
from interaction_lab.tasks import generate,max_independent_set
from interaction_lab.protocol import trial,next_step,append_response,digest
from interaction_lab.scoring import score_response,score_trial


class LabTests(unittest.TestCase):
    def setUp(self):
        self.tasks,self.keys=generate(7,1,8)
        self.task,self.key=self.tasks[0],self.keys[0]

    def test_exact_solver(self):
        self.assertEqual(len(max_independent_set(4,[(0,1),(1,2),(2,3),(3,0)])),2)
        self.assertEqual(len(max_independent_set(5,[])),5)

    def test_reproducible_tasks_and_separate_keys(self):
        self.assertEqual(generate(7,1,8),(self.tasks,self.keys))
        self.assertNotIn("optimal_size",self.task)
        self.assertNotIn("example_witness",self.task)

    def test_oracle_accepts_any_optimal_witness(self):
        t={"id":"x","vertices":["a","b","c","d"],"edges":[["a","b"],["c","d"]]}
        k={"id":"x","optimal_size":2,"example_witness":["a","c"]}
        self.assertTrue(score_response(t,k,'{"vertices":["b","d"]}')["optimal"])
        self.assertFalse(score_response(t,k,'{"vertices":["a","b"]}')["valid"])
        self.assertFalse(score_response(t,k,'{"vertices":["a","a"]}')["valid"])
        self.assertFalse(score_response(t,k,'{"vertices":["x"]}')["valid"])
        self.assertFalse(score_response(t,k,'not JSON')["valid"])

    def full_round(self,t):
        for a in "ABC":
            step=next_step(t)
            self.assertEqual(step["received_step_ids"],[])
            append_response(t,f"r1-{a}",f"output {a}",{})

    def test_independent_has_no_peer_exposure(self):
        t=trial(self.task,"independent",["x","y","z"],"judge","test")
        self.full_round(t)
        self.assertEqual(next_step(t)["received_step_ids"],["r1-A"])
        self.assertNotIn("output B",next_step(t)["prompt"])

    def test_ring_and_frozen_round(self):
        t=trial(self.task,"ring",["x","y","z"],"judge","test")
        self.full_round(t)
        self.assertEqual(next_step(t)["received_step_ids"],["r1-A","r1-C"])
        append_response(t,"r2-A","SECOND ROUND SECRET",{})
        p=next_step(t)
        self.assertEqual(p["received_step_ids"],["r1-B","r1-A"])
        self.assertNotIn("SECOND ROUND SECRET",p["prompt"])

    def test_full_exposure_and_fixed_synthesis(self):
        t=trial(self.task,"all-to-all",["x","y","z"],"judge","test")
        self.full_round(t)
        for a in "ABC":
            self.assertEqual(set(next_step(t)["received_step_ids"]),{"r1-A","r1-B","r1-C"})
            append_response(t,f"r2-{a}",json.dumps({"vertices":self.key["example_witness"]}),{})
        self.assertEqual(next_step(t)["received_step_ids"],["r2-A","r2-B","r2-C"])
        append_response(t,"r3-S",json.dumps({"vertices":self.key["example_witness"]}),{})
        self.assertIsNone(next_step(t))
        scores=score_trial(t,self.key)
        self.assertTrue(scores["complete"])
        self.assertTrue(scores["steps"][-1]["optimal"])
        self.assertEqual(t["steps"][0]["prompt_sha256"],digest(t["steps"][0]["prompt"]))

    def test_reject_out_of_order_and_empty(self):
        t=trial(self.task,"ring",["x","y","z"],"judge","test")
        with self.assertRaises(ValueError):
            append_response(t,"r1-C","wrong",{})
        with self.assertRaises(ValueError):
            append_response(t,"r1-A"," ",{})
        self.assertEqual(t["steps"],[])

if __name__=="__main__":
    unittest.main()
