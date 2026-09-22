API_HOST = 'https://cloud-api.yandex.net/'
API_VERSION = 'v1'

DISK_INFO_URL = f'{API_HOST}{API_VERSION}/disk/'
REQUEST_UPLOAD_URL = f'{API_HOST}{API_VERSION}/disk/resources/upload'
DOWNLOAD_LINK_URL = f'{API_HOST}{API_VERSION}/disk/resources/download'

SHORT_ID_LENGTH = 6
SHORT_ID_MAX_LENGTH = 16
SHORT_ID_MAX_ATTEMPTS = 10
SHORT_ID_CHARS = (
    'abcdefghijklmnopqrstuvwxyz'
    'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    '0123456789'
)
RESERVED_SHORT_IDS = frozenset({'files'})

URL_MAP_SHORT_MAX_LENGTH = SHORT_ID_MAX_LENGTH

URL_MAP_ORIGINAL_LABEL = 'Длинная ссылка'
URL_MAP_CUSTOM_ID_LABEL = 'Ваш вариант короткой ссылки'
URL_MAP_SUBMIT_LABEL = 'Создать'
FILES_FIELD_LABEL = 'Выберите файлы'
FILES_SUBMIT_LABEL = 'Загрузить'

DUPLICATED_CUSTOM_ID_MSG = (
    'Предложенный вариант короткой ссылки уже существует.'
)
INVALID_CUSTOM_ID_MSG = 'Указано недопустимое имя для короткой ссылки'
EMPTY_BODY_MSG = 'Отсутствует тело запроса'
URL_REQUIRED_MSG = '"url" является обязательным полем!'
SHORT_ID_NOT_FOUND_MSG = 'Указанный id не найден'
SHORT_ID_GENERATION_ERROR_MSG = (
    'Не удалось сгенерировать уникальный короткий идентификатор.'
)

FILES_UPLOAD_SUCCESS_MSG = 'Файлы успешно загружены!'
FILES_UPLOAD_ERROR_MSG = (
    'Не удалось загрузить файлы. Попробуйте ещё раз.'
)

FLASH_CATEGORY_ERROR = 'error'
FLASH_CATEGORY_SUCCESS = 'success'

CUSTOM_ID_PATTERN = r'^[A-Za-z0-9]{1,%d}$' % SHORT_ID_MAX_LENGTH
