# orjson support is dropped and will be removed later
# this is kept for backwards-compatibility

import json


def dumps(value):
    return json.dumps(value, separators=(",", ":")).encode()


def loads(value):
    return json.loads(value)
