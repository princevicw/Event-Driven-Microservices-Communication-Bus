from core import Worker

if __name__ == "__main__":
    worker = Worker(max_retries=3)
    test_message = {"id": 1, "content": "Test message"}
    try:
        worker.process(test_message)
    except Exception as e:
        print(f"Failed to process message after retries: {e}")
