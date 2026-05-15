import unittest
from src.core import Worker

class TestWorker(unittest.TestCase):
    def test_process_success(self):
        worker = Worker(max_retries=3)
        message = {"id": 1, "content": "Test message"}
        try:
            worker.process(message)
        except Exception:
            self.fail("Worker.process() raised Exception unexpectedly!")

    def test_process_failure(self):
        worker = Worker(max_retries=0)
        message = {"id": 2, "content": "Test message"}
        with self.assertRaises(Exception):
            worker.process(message)

if __name__ == "__main__":
    unittest.main()
