from flask_wtf import FlaskForm
from flask_wtf.file import MultipleFileField
from wtforms import StringField, SubmitField, URLField
from wtforms.validators import DataRequired, Length, Optional, Regexp

from yacut.constants import (
    CUSTOM_ID_PATTERN,
    FILES_FIELD_LABEL,
    FILES_SUBMIT_LABEL,
    INVALID_CUSTOM_ID_MSG,
    SHORT_ID_MAX_LENGTH,
    URL_MAP_CUSTOM_ID_LABEL,
    URL_MAP_ORIGINAL_LABEL,
    URL_MAP_SUBMIT_LABEL,
)


class URLMapForm(FlaskForm):
    """Форма для создания короткой ссылки на главной странице."""

    original_link = URLField(
        URL_MAP_ORIGINAL_LABEL,
        validators=[DataRequired()],
    )
    custom_id = StringField(
        URL_MAP_CUSTOM_ID_LABEL,
        validators=[
            Optional(),
            Length(max=SHORT_ID_MAX_LENGTH),
            Regexp(
                CUSTOM_ID_PATTERN,
                message=INVALID_CUSTOM_ID_MSG,
            ),
        ],
    )
    submit = SubmitField(URL_MAP_SUBMIT_LABEL)


class FileUploadForm(FlaskForm):
    """Форма для загрузки файлов на Яндекс Диск."""

    files = MultipleFileField(
        FILES_FIELD_LABEL,
        validators=[DataRequired()],
    )
    submit = SubmitField(FILES_SUBMIT_LABEL)
