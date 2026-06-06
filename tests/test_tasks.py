import unittest

from app.tasks import Task, completion_percent, pending_titles


class TaskTests(unittest.TestCase):
    def test_empty_list_is_zero_percent(self):
        self.assertEqual(completion_percent([]), 0)

    def test_completion_percent(self):
        tasks = [Task("ship demo", True), Task("collect feedback")]
        self.assertEqual(completion_percent(tasks), 50)

    def test_pending_titles(self):
        tasks = [Task("ship demo", True), Task("collect feedback")]
        self.assertEqual(pending_titles(tasks), ["collect feedback"])


if __name__ == "__main__":
    unittest.main()
