import unittest
from demo.event_pipeline import InvalidEvent, normalize_event

class EventPipelineTests(unittest.TestCase):
    def test_normalization_is_stable(self):
        a = normalize_event({"kind":"notice","title":" Update ","body":"token=secret","occurred_at":"2026-12-13T17:00:00Z"})
        b = normalize_event({"kind":"notice","title":"Update","body":"token=secret","occurred_at":"2026-12-13T18:00:00+01:00"})
        self.assertEqual(a.fingerprint, b.fingerprint)
        self.assertNotIn("secret", a.body)

    def test_rejects_unknown_kind(self):
        with self.assertRaises(InvalidEvent):
            normalize_event({"kind":"execute","title":"x","body":"y","occurred_at":"2026-12-13T17:00:00Z"})

if __name__ == "__main__":
    unittest.main()
