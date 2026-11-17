from src.core.job.mapper import Mapper
from src.student_jobs.common.text import tokenize


class CleanWordCountMapper(Mapper):
    def map(self, record, emit):
        for word in tokenize(record):
            emit(word, 1)
