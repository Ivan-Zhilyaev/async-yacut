import re
from http import HTTPStatus

from flask import jsonify
from flask import request
from flask import url_for

from yacut import app
from yacut import db
from yacut.constants import CUSTOM_ID_PATTERN
from yacut.constants import DUPLICATED_CUSTOM_ID_MSG
from yacut.constants import EMPTY_BODY_MSG
from yacut.constants import INVALID_CUSTOM_ID_MSG
from yacut.constants import SHORT_ID_LENGTH
from yacut.constants import SHORT_ID_NOT_FOUND_MSG
from yacut.constants import URL_REQUIRED_MSG
from yacut.error_handlers import InvalidAPIUsage
from yacut.models import URLMap
from yacut.utils import get_unique_short_id
from yacut.utils import is_short_id_taken


@app.route('/api/id/', methods=['POST'])
def create_short_link():
    """Создать короткую ссылку через API."""
    data = request.get_json(silent=True)

    if data is None:
        raise InvalidAPIUsage(EMPTY_BODY_MSG)

    if 'url' not in data:
        raise InvalidAPIUsage(URL_REQUIRED_MSG)

    custom_id = (data.get('custom_id') or '').strip()

    if custom_id:
        if not re.fullmatch(CUSTOM_ID_PATTERN, custom_id):
            raise InvalidAPIUsage(INVALID_CUSTOM_ID_MSG)
        if is_short_id_taken(custom_id):
            raise InvalidAPIUsage(DUPLICATED_CUSTOM_ID_MSG)
        short = custom_id
    else:
        short = get_unique_short_id(SHORT_ID_LENGTH)

    url_map = URLMap(original=data['url'], short=short)
    db.session.add(url_map)
    db.session.commit()

    return jsonify({
        'url': data['url'],
        'short_link': url_for(
            'redirect_view',
            short_id=short,
            _external=True,
        ),
    }), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/', methods=['GET'])
def get_original_link(short_id):
    """Получить оригинальную ссылку по короткому идентификатору."""
    url_map = URLMap.query.filter_by(short=short_id).first()

    if url_map is None:
        raise InvalidAPIUsage(
            SHORT_ID_NOT_FOUND_MSG,
            HTTPStatus.NOT_FOUND,
        )

    return jsonify({'url': url_map.original}), HTTPStatus.OK
