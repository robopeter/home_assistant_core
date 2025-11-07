"""The rest component constants."""

from homeassistant.util.ssl import SSLCipherList

DOMAIN = "restfuller"

DEFAULT_METHOD = "GET"
DEFAULT_VERIFY_SSL = True
DEFAULT_SSL_CIPHER_LIST = SSLCipherList.PYTHON_DEFAULT
DEFAULT_FORCE_UPDATE = False
DEFAULT_ENCODING = "UTF-8"
CONF_ENCODING = "encoding"
CONF_SSL_CIPHER_LIST = "ssl_cipher_list"

DEFAULT_BINARY_SENSOR_NAME = "RESTfuller Binary Sensor"
DEFAULT_SENSOR_NAME = "RESTfuller Sensor"
CONF_JSON_ATTRS = "json_attributes"
CONF_JSON_ATTRS_PATH = "json_attributes_path"

REST_IDX = "restfuller_idx"
PLATFORM_IDX = "platform_idx"

COORDINATOR = "coordinator"
REST = "restfuller"

REST_DATA = "restfuller_data"

METHODS = ["POST", "GET"]

XML_MIME_TYPES = (
    "application/rss+xml",
    "application/xhtml+xml",
    "application/xml",
    "text/xml",
)

CONF_PAYLOAD_TEMPLATE = "payload_template"
