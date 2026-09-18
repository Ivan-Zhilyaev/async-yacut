import asyncio
import urllib.parse

import aiohttp

from yacut import app
from yacut.constants import DOWNLOAD_LINK_URL
from yacut.constants import REQUEST_UPLOAD_URL


def get_auth_headers() -> dict:
    """Вернуть заголовок авторизации для API Яндекс Диска."""
    token = app.config['DISK_TOKEN']
    return {'Authorization': f'OAuth {token}'}


async def upload_files_to_disk(files) -> list:
    """Загрузить файлы на Яндекс Диск и вернуть ссылки для скачивания."""
    if not files:
        return []
    async with aiohttp.ClientSession() as session:
        tasks = [
            asyncio.ensure_future(upload_one_file(session, file))
            for file in files
        ]
        return await asyncio.gather(*tasks)


async def upload_one_file(session, file) -> str:
    """Загрузить один файл на Яндекс Диск и вернуть ссылку."""
    upload_href = await get_upload_href(session, file.filename)
    disk_path = await put_file_to_disk(session, upload_href, file)
    return await get_download_href(session, disk_path)


async def get_upload_href(session, filename: str) -> str:
    """Получить у Яндекс Диска ссылку для загрузки файла."""
    params = {
        'path': 'app:/{}'.format(filename),
        'overwrite': 'True',
    }
    async with session.get(
        REQUEST_UPLOAD_URL,
        headers=get_auth_headers(),
        params=params,
    ) as response:
        data = await response.json()
        return data['href']


async def put_file_to_disk(session, upload_href: str, file) -> str:
    """Загрузить файл по ссылке и вернуть путь к нему на Диске."""
    async with session.put(upload_href, data=file.read()) as response:
        location = response.headers['Location']
    location = urllib.parse.unquote(location)
    return location.replace('/disk', '')


async def get_download_href(session, disk_path: str) -> str:
    """Получить у Яндекс Диска ссылку для скачивания файла."""
    params = {'path': disk_path}
    async with session.get(
        DOWNLOAD_LINK_URL,
        headers=get_auth_headers(),
        params=params,
    ) as response:
        data = await response.json()
        return data['href']
