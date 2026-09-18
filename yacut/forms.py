from flask_wtf import FlaskForm
from flask_wtf.file import MultipleFileField
from wtforms import StringField
from wtforms import SubmitField
from wtforms import URLField
from wtforms.validators import DataRequired
from wtforms.validators import Length
from wtforms.validators import Optional
from wtforms.validators import Regexp

from yacut.constants import CUSTOM_ID_PATTERN
from yacut.constants import FILES_FIELD_LABEL
from yacut.constants import FILES_SUBMIT_LABEL
from yacut.constants import INVALID_CUSTOM_ID_MSG
from yacut.constants import SHORT_ID_MAX_LENGTH
from yacut.constants import URL_MAP_CUSTOM_ID_LABEL
from yacut.constants import URL_MAP_ORIGINAL_LABEL
from yacut.constants import URL_MAP_SUBMIT_LABEL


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
