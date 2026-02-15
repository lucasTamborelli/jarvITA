import sqlite3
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

    
class Database:
	def __init__(self, db_path: str = 'jarvita_event.db'):
		self.db_path = db_path
		conn = sqlite3.connect(self.db_path)
		conn.execute("CREATE TABLE IF NOT EXISTS events (id, name, cat, sub, ts, dt)")
		conn.close()
        
	def create_event(self, event: Event):
		conn = sqlite3.connect(self.db_path)
		event_data = vars(event).values() 
		conn.execute('INSERT INTO events VALUES (?, ?, ?, ?, ?, ?)', list(event_data))
		conn.commit()
		conn.close()
		
	def get_event(self, event_id: str):
		cursor = self.connection.cursor()
		cursor.execute('SELECT * FROM events WHERE id = ?', (event_id,))
		row = cursor.fetchone()
		
		if row:
			event = Event()
			event.id, event.name, event.category, event.subcategory, event.timestamp, event.datetime = row
			return event
		return None
	
	def delete_event(self, event_id: str):
		cursor = self.connection.cursor()
		cursor.execute('DELETE FROM events WHERE id = ?', (event_id,))
		self.connection.commit()
		return cursor.rowcount > 0
