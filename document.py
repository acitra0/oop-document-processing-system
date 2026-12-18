import itertools
from datetime import datetime
import re
from collections import Counter

class Document:
    _id_counter = itertools.count(start=1)

    def __init__(self, title, path, file_type, content):
        self.id = next(self._id_counter)
        self.loaded_at = datetime.now()
        self.title = title
        self.path = path
        self.file_type = file_type
        self.content = content
        
        self.total_words = len(content.split())
        self.total_lines = len(content.splitlines())
        self.nonblank_lines = sum(1 for line in content.splitlines() if line.strip())
        self.unique_words = len(set(content.lower().split()))

        words = content.split()
        total_chars = sum(len(word) for word in words)
        self.avg_word_length = total_chars / len(words)

        re_words = re.findall(r'\b\w+\b', content.lower())
        self.frequent_words = Counter(re_words).most_common(5)