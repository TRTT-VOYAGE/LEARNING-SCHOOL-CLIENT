"""A small, dependency-free tracker for the 114 surahs in IQRA.

Progress is in-memory only. Al-Fatihah (1) is the Owner-designated first
completed entry for the current IQRA milestone. Pass an empty iterable to
construct a fresh 0/114 tracker. A code status is not independent proof of
any person's reading or understanding.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True, slots=True)
class Surah:
    number: int
    name: str


SURAH_LIST: tuple[Surah, ...] = (
    Surah(1, "Al-Fatihah"),
    Surah(2, "Al-Baqarah"),
    Surah(3, "Ali 'Imran"),
    Surah(4, "An-Nisa"),
    Surah(5, "Al-Ma'idah"),
    Surah(6, "Al-An'am"),
    Surah(7, "Al-A'raf"),
    Surah(8, "Al-Anfal"),
    Surah(9, "At-Tawbah"),
    Surah(10, "Yunus"),
    Surah(11, "Hud"),
    Surah(12, "Yusuf"),
    Surah(13, "Ar-Ra'd"),
    Surah(14, "Ibrahim"),
    Surah(15, "Al-Hijr"),
    Surah(16, "An-Nahl"),
    Surah(17, "Al-Isra"),
    Surah(18, "Al-Kahf"),
    Surah(19, "Maryam"),
    Surah(20, "Ta-Ha"),
    Surah(21, "Al-Anbiya"),
    Surah(22, "Al-Hajj"),
    Surah(23, "Al-Mu'minun"),
    Surah(24, "An-Nur"),
    Surah(25, "Al-Furqan"),
    Surah(26, "Ash-Shu'ara"),
    Surah(27, "An-Naml"),
    Surah(28, "Al-Qasas"),
    Surah(29, "Al-Ankabut"),
    Surah(30, "Ar-Rum"),
    Surah(31, "Luqman"),
    Surah(32, "As-Sajdah"),
    Surah(33, "Al-Ahzab"),
    Surah(34, "Saba"),
    Surah(35, "Fatir"),
    Surah(36, "Ya-Sin"),
    Surah(37, "As-Saffat"),
    Surah(38, "Sad"),
    Surah(39, "Az-Zumar"),
    Surah(40, "Ghafir"),
    Surah(41, "Fussilat"),
    Surah(42, "Ash-Shura"),
    Surah(43, "Az-Zukhruf"),
    Surah(44, "Ad-Dukhan"),
    Surah(45, "Al-Jathiyah"),
    Surah(46, "Al-Ahqaf"),
    Surah(47, "Muhammad"),
    Surah(48, "Al-Fath"),
    Surah(49, "Al-Hujurat"),
    Surah(50, "Qaf"),
    Surah(51, "Adh-Dhariyat"),
    Surah(52, "At-Tur"),
    Surah(53, "An-Najm"),
    Surah(54, "Al-Qamar"),
    Surah(55, "Ar-Rahman"),
    Surah(56, "Al-Waqi'ah"),
    Surah(57, "Al-Hadid"),
    Surah(58, "Al-Mujadilah"),
    Surah(59, "Al-Hashr"),
    Surah(60, "Al-Mumtahanah"),
    Surah(61, "As-Saff"),
    Surah(62, "Al-Jumu'ah"),
    Surah(63, "Al-Munafiqun"),
    Surah(64, "At-Taghabun"),
    Surah(65, "At-Talaq"),
    Surah(66, "At-Tahrim"),
    Surah(67, "Al-Mulk"),
    Surah(68, "Al-Qalam"),
    Surah(69, "Al-Haqqah"),
    Surah(70, "Al-Ma'arij"),
    Surah(71, "Nuh"),
    Surah(72, "Al-Jinn"),
    Surah(73, "Al-Muzzammil"),
    Surah(74, "Al-Muddaththir"),
    Surah(75, "Al-Qiyamah"),
    Surah(76, "Al-Insan"),
    Surah(77, "Al-Mursalat"),
    Surah(78, "An-Naba"),
    Surah(79, "An-Nazi'at"),
    Surah(80, "Abasa"),
    Surah(81, "At-Takwir"),
    Surah(82, "Al-Infitar"),
    Surah(83, "Al-Mutaffifin"),
    Surah(84, "Al-Inshiqaq"),
    Surah(85, "Al-Buruj"),
    Surah(86, "At-Tariq"),
    Surah(87, "Al-A'la"),
    Surah(88, "Al-Ghashiyah"),
    Surah(89, "Al-Fajr"),
    Surah(90, "Al-Balad"),
    Surah(91, "Ash-Shams"),
    Surah(92, "Al-Layl"),
    Surah(93, "Ad-Duha"),
    Surah(94, "Ash-Sharh"),
    Surah(95, "At-Tin"),
    Surah(96, "Al-Alaq"),
    Surah(97, "Al-Qadr"),
    Surah(98, "Al-Bayyinah"),
    Surah(99, "Az-Zalzalah"),
    Surah(100, "Al-Adiyat"),
    Surah(101, "Al-Qari'ah"),
    Surah(102, "At-Takathur"),
    Surah(103, "Al-Asr"),
    Surah(104, "Al-Humazah"),
    Surah(105, "Al-Fil"),
    Surah(106, "Quraysh"),
    Surah(107, "Al-Ma'un"),
    Surah(108, "Al-Kawthar"),
    Surah(109, "Al-Kafirun"),
    Surah(110, "An-Nasr"),
    Surah(111, "Al-Masad"),
    Surah(112, "Al-Ikhlas"),
    Surah(113, "Al-Falaq"),
    Surah(114, "An-Nas"),
)

TOTAL_SURAHS = 114
SURAH_BY_NUMBER = {surah.number: surah for surah in SURAH_LIST}

# Documented study segments do not count as completed Surahs.
# Al-Baqarah (2), documented segments: verses 1–101, are in progress.
IN_PROGRESS_SURAH_RANGES: dict[int, tuple[tuple[int, int], ...]] = {
    2: ((1, 101),),
}


def get_in_progress_verses(surah_number: int) -> tuple[tuple[int, int], ...]:
    """Return documented verse ranges without changing completed progress."""
    if type(surah_number) is not int or surah_number not in SURAH_BY_NUMBER:
        raise ValueError(f"Invalid surah number: {surah_number!r}")
    return IN_PROGRESS_SURAH_RANGES.get(surah_number, ())

# Owner-directed initial journey state: the first Surah entry is complete.
# Pass () explicitly to start a fresh tracker at 0/114.
DEFAULT_COMPLETED_NUMBERS: tuple[int, ...] = (1,)


class ProgressTracker:
    """Track completed surah numbers and calculate remaining work."""

    def __init__(
        self, completed_numbers: Iterable[int] = DEFAULT_COMPLETED_NUMBERS
    ) -> None:
        numbers = set(completed_numbers)
        invalid = [number for number in numbers if type(number) is not int or number not in SURAH_BY_NUMBER]
        if invalid:
            raise ValueError(f"Invalid surah number(s): {sorted(map(str, invalid))}")
        self._completed = numbers

    @property
    def completed_numbers(self) -> frozenset[int]:
        return frozenset(self._completed)

    @property
    def completed_count(self) -> int:
        return len(self._completed)

    @property
    def remaining_count(self) -> int:
        return TOTAL_SURAHS - self.completed_count

    @property
    def progress_percent(self) -> float:
        return round((self.completed_count / TOTAL_SURAHS) * 100, 2)

    @property
    def completed_surahs(self) -> tuple[Surah, ...]:
        return tuple(s for s in SURAH_LIST if s.number in self._completed)

    @property
    def remaining_surahs(self) -> tuple[Surah, ...]:
        return tuple(s for s in SURAH_LIST if s.number not in self._completed)

    def mark_completed(self, number: int) -> None:
        self._validate_number(number)
        self._completed.add(number)

    def mark_incomplete(self, number: int) -> None:
        self._validate_number(number)
        self._completed.discard(number)

    @staticmethod
    def _validate_number(number: int) -> None:
        if type(number) is not int or number not in SURAH_BY_NUMBER:
            raise ValueError(f"Invalid surah number: {number!r}")


if __name__ == "__main__":
    tracker = ProgressTracker()
    print(f"Completed: {tracker.completed_count}/{TOTAL_SURAHS}")
    print(f"Remaining: {tracker.remaining_count}/{TOTAL_SURAHS}")
    print(f"Progress: {tracker.progress_percent:.2f}%")
