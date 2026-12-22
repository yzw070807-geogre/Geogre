import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


class TestMain(unittest.TestCase):
    def test_imports(self) -> None:
        import main

        self.assertTrue(callable(main.main))


if __name__ == "__main__":
    unittest.main()
