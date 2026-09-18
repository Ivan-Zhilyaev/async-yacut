from datetime import datetime

from yacut import db
from yacut.constants import URL_MAP_SHORT_MAX_LENGTH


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
