import random

from yacut.constants import RESERVED_SHORT_IDS
from yacut.constants import SHORT_ID_CHARS
from yacut.constants import SHORT_ID_LENGTH
from yacut.models import URLMap


def is_short_id_taken(short_id: str) -> bool:
    """Проверить, занят ли короткий идентификатор."""
    if short_id in RESERVED_SHORT_IDS:
        return True
    return URLMap.query.filter_by(short=short_id).first() is not None


def get_unique_short_id(length: int = SHORT_ID_LENGTH) -> str:
    """Вернуть уникальный короткий идентификатор заданной длины."""
    while True:
        short_id = ''.join(
            random.choices(SHORT_ID_CHARS, k=length)
        )
        if not is_short_id_taken(short_id):
            return short_id
