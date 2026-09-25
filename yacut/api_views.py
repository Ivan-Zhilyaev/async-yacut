from http import HTTPStatus

from flask import jsonify, request

from yacut import app
from yacut.constants import (
    EMPTY_BODY_MSG,
    SHORT_ID_NOT_FOUND_MSG,
    URL_REQUIRED_MSG,
)
from yacut.error_handlers import InvalidAPIUsage
from yacut.exceptions import ShortLinkError
from yacut.models import URLMap


@app.route('/api/id/', methods=['POST'])
def create_short_link():
    """Создать короткую ссылку через API."""
    data = request.get_json(silent=True)

    if data is None:
        raise InvalidAPIUsage(EMPTY_BODY_MSG)

    if 'url' not in data:
        raise InvalidAPIUsage(URL_REQUIRED_MSG)

    try:
        url_map = URLMap.create(
            original=data['url'],
            custom_id=data.get('custom_id'),
        )
    except ShortLinkError as error:
        raise InvalidAPIUsage(error.message)

    return jsonify(url_map.to_dict()), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/', methods=['GET'])
def get_original_link(short_id):
    """Получить оригинальную ссылку по короткому идентификатору."""
    url_map = URLMap.get_by_short_id(short_id)

    if url_map is None:
        raise InvalidAPIUsage(
            SHORT_ID_NOT_FOUND_MSG,
            HTTPStatus.NOT_FOUND,
        )

    return jsonify({'url': url_map.original}), HTTPStatus.OK
