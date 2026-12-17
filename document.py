import itertools
from datetime import datetime

class Document:
    _id_counter = itertools.count(start=1)

    def __init__(self, title, path, file_type, content):
        self.id = next(self._id_counter)
        self.loaded_at = datetime.now()
        self.title = title
        self.path = path
        self.file_type = file_type
        self.content = content