import pytest
from pubsub_engine import PubSubEngine
from worker import Worker
from message import Message

def test_pubsub():
    engine = PubSubEngine()
    engine.create_topic("test_topic")

    worker = Worker(max_retries=2)
    engine.subscribe("test_topic", worker)

    message = Message("Test Message")
    engine.publish("test_topic", message)

    engine.start()
    assert not engine.dlq.empty()
