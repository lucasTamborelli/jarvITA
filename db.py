from time import time
from uuid import uuid4
class Event:
    def __init__(self):
        self.id: str = str(uuid4())
        self.name: str = ''
        self.category: str = ''
        self.subcategory: str = ''
        self.timestamp: int = round(time())
        self.datetime: int = 0

    
