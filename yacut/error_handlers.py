from http import HTTPStatus

from flask import jsonify
from flask import render_template

from yacut import app
from yacut import db


class InvalidAPIUsage(Exception):
    """Исключение для ошибок API с JSON-ответом."""

    status_code = HTTPStatus.BAD_REQUEST

    def __init__(self, message: str, status_code: int = None):
        super().__init__(message)
        self.message = message
        if status_code is not None:
            self.status_code = status_code

    def to_dict(self) -> dict:
        return {'message': self.message}


@app.errorhandler(InvalidAPIUsage)
def handle_invalid_api_usage(error: InvalidAPIUsage):
    """Вернуть JSON с сообщением об ошибке API."""
    return jsonify(error.to_dict()), error.status_code


@app.errorhandler(HTTPStatus.NOT_FOUND)
def handle_404(error):
    """Вернуть HTML-страницу 404."""
    return render_template('errors/404.html'), HTTPStatus.NOT_FOUND


@app.errorhandler(HTTPStatus.INTERNAL_SERVER_ERROR)
def handle_500(error):
    """Вернуть HTML-страницу 500."""
    db.session.rollback()
    return render_template('errors/500.html'), HTTPStatus.INTERNAL_SERVER_ERROR
