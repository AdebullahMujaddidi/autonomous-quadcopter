import tempfile
import unittest
from pathlib import Path
from plot_mission import load_events

class MissionTests(unittest.TestCase):
    def test_measured_intervals(self):
        events = load_events()
        self.assertEqual(len(events), 2)
        self.assertAlmostEqual(events[1][-1][0], 15.02, places=2)
        self.assertAlmostEqual(events[2][-1][0], 28.07, places=2)

    def test_disarm_flags(self):
        events = load_events()
        self.assertEqual(events[1][-1][1], "Disarm (forced)")
        self.assertEqual(events[2][-1][1], "Disarm")
        self.assertIn("RTL", [name for _, name in events[2]])

    def test_reject_bad_timing(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "events.csv"
            file.write_text("attempt,elapsed_s,event\n1,2,Arm\n1,1,Disarm\n")
            with self.assertRaises(ValueError):
                load_events(file)

if __name__ == "__main__":
    unittest.main()
