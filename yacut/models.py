import random
import re
from datetime import datetime

from flask import url_for

from yacut import db
from yacut.constants import (
    CUSTOM_ID_PATTERN,
    DUPLICATED_CUSTOM_ID_MSG,
    INVALID_CUSTOM_ID_MSG,
    RESERVED_SHORT_IDS,
    SHORT_ID_CHARS,
    SHORT_ID_GENERATION_ERROR_MSG,
    SHORT_ID_LENGTH,
    SHORT_ID_MAX_ATTEMPTS,
    URL_MAP_SHORT_MAX_LENGTH,
)
from yacut.error_handlers import InvalidAPIUsage


class URLMap(db.Model):
    """Модель для хранения соответствий коротких и длинных ссылок."""

    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.Text, nullable=False)
    short = db.Column(
        db.String(URL_MAP_SHORT_MAX_LENGTH),
        unique=True,
        nullable=False,
        index=True,
    )
    timestamp = db.Column(
        db.DateTime,
        index=True,
        default=datetime.utcnow,
    )

    def __repr__(self):
        return f'<URLMap {self.short} -> {self.original}>'

    def to_dict(self):
        """Сериализовать объект для API."""
        return {
            'url': self.original,
            'short_link': self.get_short_url(),
        }

    def get_short_url(self):
        """Вернуть полную короткую ссылку."""
        return url_for(
            'redirect_view',
            short_id=self.short,
            _external=True,
        )

    @staticmethod
    def get_by_short_id(short_id):
        """Найти запись по короткому идентификатору."""
        return URLMap.query.filter_by(short=short_id).first()

    @staticmethod
    def get_unique_short_id(length=SHORT_ID_LENGTH):
        """Сгенерировать уникальный короткий идентификатор."""
        for _ in range(SHORT_ID_MAX_ATTEMPTS):
            short_id = ''.join(
                random.choices(SHORT_ID_CHARS, k=length)
            )
            if URLMap.get_by_short_id(short_id) is None:
                return short_id
        raise InvalidAPIUsage(SHORT_ID_GENERATION_ERROR_MSG)

    @staticmethod
    def create(original, custom_id=None):
        """Создать и сохранить новую короткую ссылку."""
        if custom_id:
            if not re.fullmatch(CUSTOM_ID_PATTERN, custom_id):
                raise InvalidAPIUsage(INVALID_CUSTOM_ID_MSG)
            if custom_id in RESERVED_SHORT_IDS:
                raise InvalidAPIUsage(DUPLICATED_CUSTOM_ID_MSG)
            if URLMap.get_by_short_id(custom_id) is not None:
                raise InvalidAPIUsage(DUPLICATED_CUSTOM_ID_MSG)
            short = custom_id
        else:
            short = URLMap.get_unique_short_id()

        url_map = URLMap(original=original, short=short)
        db.session.add(url_map)
        db.session.commit()
        return url_map
