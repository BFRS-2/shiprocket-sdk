# shiprocket-python

Shiprocket API SDK for Python >= 3.11. **Preview.** Published on PyPI as `shiprocket-python`. Import name: `shiprocket_sdk`.

```python
import os
from shiprocket_sdk import Shiprocket, ShiprocketError

with Shiprocket(os.environ["SHIPROCKET_TOKEN"]) as sr:
    try:
        countries = sr.list_countries()
        order = sr.get_order(id=123456)
    except ShiprocketError as e:
        print(e.kind, e.status, e.body)
```

- One method per `operationId` in snake_case (75). Arguments are those of the generated function
  (path and query parameters as keywords, `body=` as a dict or the generated model).
- Returns decoded JSON (`dict` / `list`), `str` for text and CSV responses, `bytes` otherwise.
- Options: `base_url`, `serviceability_base_url`, `timeout` (30 s), `max_retries` for GETs (2), `transport`,
  `debug`. Per call: `timeout=`, `retries=` (writes: opt-in only).

Docs: https://apidocs.shiprocket.in. Licence: see LICENSE (proprietary). Support: support@shiprocket.in.
