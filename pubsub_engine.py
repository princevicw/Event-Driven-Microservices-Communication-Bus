import queue
from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4

class PubSubEngine:
    def __init__(self):
        self.topics = {}
        self.dlq = queue.Queue()  # Dead-Letter Queue

    def create_topic(self, topic_name):
        if topic_name not in self.topics:
            self.topics[topic_name] = {"queue": queue.Queue(), "subscribers": []}

    def publish(self, topic_name, message):
        if topic_name in self.topics:
            self.topics[topic_name]["queue"].put(message)

    def subscribe(self, topic_name, subscriber):
        if topic_name in self.topics:
            self.topics[topic_name]["subscribers"].append(subscriber)

    def start(self):
        for topic_name, topic_data in self.topics.items():
            for subscriber in topic_data["subscribers"]:
                executor = ThreadPoolExecutor(max_workers=1)
                executor.submit(self._process_messages, topic_data["queue"], subscriber)

    def _process_messages(self, message_queue, subscriber):
        while True:
            try:
                message = message_queue.get()
                subscriber.process(message)
            except Exception as e:
                print(f"Error processing message: {e}")
                self.dlq.put(message)
