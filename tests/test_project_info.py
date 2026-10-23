import unittest

from app.project_info import get_project_name


class TestProjectInfo(unittest.TestCase):
    def test_get_project_name(self):
        self.assertEqual(
            get_project_name(),
            "AI Vision Intelligence Platform",
        )


if __name__ == "__main__":
    unittest.main()