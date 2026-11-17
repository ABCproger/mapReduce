from src.core.job.reducer import Reducer


class VowelRatioReducer(Reducer):
    def reduce(self, key, values, emit):
        words = total_vowels = total_consonants = 0
        for vowels, consonants in values:
            words += 1
            total_vowels += vowels
            total_consonants += consonants

        avg_vowels = total_vowels / words
        avg_consonants = total_consonants / words
        classified = avg_vowels + avg_consonants
        vowel_pct = 100 * avg_vowels / classified if classified else 0.0
        ratio = avg_consonants / avg_vowels if avg_vowels else float("inf")

        emit(
            key,
            f"words={words}\tavg_vowels={avg_vowels:.2f}\tavg_consonants={avg_consonants:.2f}"
            f"\tvowels={vowel_pct:.1f}%\tconsonants={100 - vowel_pct:.1f}%"
            f"\tconsonants/vowels={ratio:.2f}",
        )
