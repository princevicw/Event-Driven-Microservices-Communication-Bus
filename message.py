import uuid

class Message:
    def __init__(self, content):
        self.id = str(uuid.uuid4())
        self.content = content

    def __repr__(self):
        return f"Message(id={self.id}, content={self.content})"
