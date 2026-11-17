from src.core.job.mapper import Mapper
from src.student_jobs.common.text import letters, tokenize

MIN_LENGTH = 5
TOTAL_KEY = "_total_"


class LongWordsMapper(Mapper):
    def map(self, record, emit):
        for word in tokenize(record):
            if len(letters(word)) > MIN_LENGTH:
                emit(word, 1)
                emit(TOTAL_KEY, 1)
