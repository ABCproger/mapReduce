from src.core.job.mapper import Mapper
from src.student_jobs.common.text import count_vowels_consonants, letters, tokenize


class VowelRatioMapper(Mapper):
    def map(self, record, emit):
        for word in tokenize(record):
            vowels, consonants = count_vowels_consonants(word)
            emit(f"{len(letters(word)):03d}", (vowels, consonants))
