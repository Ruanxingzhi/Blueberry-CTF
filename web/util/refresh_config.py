from flask import current_app
from util.db import db_pool
from datetime import datetime

def refresh_config():
    with db_pool.connection() as conn:
        for row in conn.execute('SELECT config_key, config_value FROM site_config').fetchall():
            k, v = row['config_key'].upper(), row['config_value']

            if k.endswith('_TIME'):
                parsed = None
                if v:
                    for fmt in ("%B %d, %Y %H:%M", "%B %d, %Y %I:%M %p"):
                        try:
                            parsed = datetime.strptime(v.strip(), fmt)
                            break
                        except ValueError:
                            continue
                v = parsed

            current_app.config[k] = v
            # print('config:', k, '=', v)
