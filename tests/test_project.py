from pathlib import Path
import unittest

class TestTechFlow(unittest.TestCase):

    def test_project_file_exists(self):
        self.assertTrue(Path("index.html").exists())

    def test_task_system_exists(self):
        content = Path("index.html").read_text(encoding="utf-8")
        self.assertIn("addTask", content)

    def test_task_columns_exist(self):
        content = Path("index.html").read_text(encoding="utf-8")
        self.assertIn("todo", content)
        self.assertIn("progress", content)
        self.assertIn("done", content)

if __name__ == "__main__":
    unittest.main()
