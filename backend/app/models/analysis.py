"""
Modele pentru baza de date
"""
from datetime import datetime

# TODO: Implementează cu SQLAlchemy când adaugi database
class Analysis:
    def __init__(self, id, user_id, file_path, created_at):
        self.id = id
        self.user_id = user_id
        self.file_path = file_path
        self.created_at = created_at
