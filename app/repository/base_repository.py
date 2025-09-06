import app.core.database as _database
class BaseRepository:
    def __init__(self):
        if _database.SessionLocal is not None:
            self.db = _database.SessionLocal()
        else:
            self.db = None
            print("DB not available, running in offline mode")
