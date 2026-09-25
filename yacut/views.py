from flask import flash, redirect, render_template

from yacut import app
from yacut.constants import (
    FILES_UPLOAD_ERROR_MSG,
    FILES_UPLOAD_SUCCESS_MSG,
    FLASH_CATEGORY_ERROR,
    FLASH_CATEGORY_SUCCESS,
)
from yacut.exceptions import ShortLinkError
from yacut.forms import FileUploadForm, URLMapForm
from yacut.models import URLMap
from yacut.yandex_disk import upload_files_to_disk


@app.route('/', methods=['GET', 'POST'])
def index_view():
    """Главная страница: создать короткую ссылку."""
    form = URLMapForm()
    short_link = None

    if form.validate_on_submit():
        try:
            url_map = URLMap.create(
                original=form.original_link.data,
                custom_id=form.custom_id.data,
            )
        except ShortLinkError as error:
            flash(error.message, FLASH_CATEGORY_ERROR)
            return render_template('index.html', form=form)
        short_link = url_map.get_short_url()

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
            return render_template('files.html', form=form)

        for file, download_link in zip(files, download_links):
            try:
                url_map = URLMap.create(original=download_link)
            except ShortLinkError as error:
                flash(error.message, FLASH_CATEGORY_ERROR)
                continue
            results.append((file.filename, url_map.get_short_url()))

        flash(FILES_UPLOAD_SUCCESS_MSG, FLASH_CATEGORY_SUCCESS)

    return render_template(
        'files.html',
        form=form,
        results=results,
    )


@app.route('/<string:short_id>')
def redirect_view(short_id):
    """Перенаправить по короткой ссылке на оригинальный адрес."""
    url_map = URLMap.query.filter_by(short=short_id).first_or_404()
    return redirect(url_map.original)
