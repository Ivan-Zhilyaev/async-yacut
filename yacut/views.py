# yacut/views.py

from flask import abort
from flask import flash
from flask import redirect
from flask import render_template
from flask import url_for

from yacut import app
from yacut import db
from yacut.constants import DUPLICATED_CUSTOM_ID_MSG
from yacut.constants import FILES_UPLOAD_ERROR_MSG
from yacut.constants import FILES_UPLOAD_SUCCESS_MSG
from yacut.constants import FLASH_CATEGORY_ERROR
from yacut.constants import FLASH_CATEGORY_SUCCESS
from yacut.constants import RESERVED_SHORT_IDS
from yacut.constants import SHORT_ID_LENGTH
from yacut.forms import FileUploadForm
from yacut.forms import URLMapForm
from yacut.models import URLMap
from yacut.utils import get_unique_short_id
from yacut.yandex_disk import upload_files_to_disk


def is_short_id_taken(short_id: str) -> bool:
    """Проверить, занят ли короткий идентификатор."""
    if short_id in RESERVED_SHORT_IDS:
        return True
    return URLMap.query.filter_by(short=short_id).first() is not None


def save_url_map(original: str, short: str) -> URLMap:
    """Сохранить соответствие оригинальной и короткой ссылки."""
    url_map = URLMap(original=original, short=short)
    db.session.add(url_map)
    db.session.commit()
    return url_map


@app.route('/', methods=['GET', 'POST'])
def index_view():
    """Главная страница: создать короткую ссылку."""
    form = URLMapForm()
    short_link = None

    if form.validate_on_submit():
        original = form.original_link.data
        custom_id = (form.custom_id.data or '').strip()

        if custom_id and is_short_id_taken(custom_id):
            flash(DUPLICATED_CUSTOM_ID_MSG, FLASH_CATEGORY_ERROR)
            return render_template('index.html', form=form)

        short = custom_id or get_unique_short_id(SHORT_ID_LENGTH)
        save_url_map(original, short)
        short_link = url_for(
            'redirect_view',
            short_id=short,
            _external=True,
        )

    return render_template(
        'index.html',
        form=form,
        short_link=short_link,
    )


@app.route('/files', methods=['GET', 'POST'])
async def files_view():
    """Страница загрузки файлов на Яндекс Диск."""
    form = FileUploadForm()
    results = []

    if form.validate_on_submit():
        files = form.files.data
        try:
            download_links = await upload_files_to_disk(files)
        except Exception:
            flash(FILES_UPLOAD_ERROR_MSG, FLASH_CATEGORY_ERROR)
            return render_template(
                'files.html',
                form=form,
                results=results,
            )

        for file, download_link in zip(files, download_links):
            short = get_unique_short_id(SHORT_ID_LENGTH)
            save_url_map(download_link, short)
            short_link = url_for(
                'redirect_view',
                short_id=short,
                _external=True,
            )
            results.append((file.filename, short_link))

        flash(FILES_UPLOAD_SUCCESS_MSG, FLASH_CATEGORY_SUCCESS)

    return render_template(
        'files.html',
        form=form,
        results=results,
    )


@app.route('/<string:short_id>')
def redirect_view(short_id):
    """Перенаправить по короткой ссылке на оригинальный адрес."""
    url_map = URLMap.query.filter_by(short=short_id).first()
    if url_map is None:
        abort(404)
    return redirect(url_map.original)
