import time

class Worker:
    def __init__(self, max_retries=3):
        self.max_retries = max_retries
        self.retry_count = {}

    def process(self, message):
        message_id = message["id"]
        if message_id not in self.retry_count:
            self.retry_count[message_id] = 0

        try:
            # Simulate message processing
            print(f"Processing message: {message}")
            if self.retry_count[message_id] < self.max_retries:
                raise Exception("Simulated processing failure")
            print(f"Message processed successfully: {message}")
        except Exception as e:
            self.retry_count[message_id] += 1
            if self.retry_count[message_id] > self.max_retries:
                raise e
            else:
                print(f"Retrying message: {message}")
                time.sleep(1)
                self.process(message)
