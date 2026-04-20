"""
═══════════════════════════════════════════════════════════════
CrimeWatch — Database Configuration Helper (AppDbContext)
═══════════════════════════════════════════════════════════════
Reads .env via python-decouple and returns the DATABASES dict
for settings.py. Supports MySQL, PostgreSQL, and SQL Server.

Flow: setup_db.py → .env → AppDbContext.py → settings.py
═══════════════════════════════════════════════════════════════
"""
from decouple import config


def get_database_config():
    """
    Build and return the Django DATABASES configuration dict.
    Reads connection details from .env file.
    Supports: MySQL, PostgreSQL, SQL Server (mssql-django).
    """
    engine = config('DB_ENGINE', default='django.db.backends.mysql')

    db_config = {
        'default': {
            'ENGINE': engine,
            'NAME': config('DB_NAME', default='crimewatch_db'),
            'USER': config('DB_USER', default='root'),
            'PASSWORD': config('DB_PASSWORD', default=''),
            'HOST': config('DB_HOST', default='localhost'),
            'PORT': config('DB_PORT', default='3306'),
        }
    }

    # ─── SQL Server specific options ────────────────────────────────
    if engine == 'mssql':
        use_win_auth = config('DB_USE_WIN_AUTH', default='False') == 'True'
        odbc_driver = config('DB_ODBC_DRIVER', default='ODBC Driver 17 for SQL Server')

        db_config['default']['OPTIONS'] = {
            'driver': odbc_driver,
        }

        if use_win_auth:
            # Windows Authentication — no user/password needed
            db_config['default']['OPTIONS']['trusted_connection'] = 'yes'
            # Remove user/password since Windows Auth is used
            db_config['default']['USER'] = ''
            db_config['default']['PASSWORD'] = ''

    # ─── MySQL specific options ─────────────────────────────────────
    elif 'mysql' in engine:
        db_config['default']['OPTIONS'] = {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        }

    # ─── PostgreSQL specific options ────────────────────────────────
    elif 'postgresql' in engine:
        db_config['default']['OPTIONS'] = {
            'client_encoding': 'UTF8',
        }

    return db_config
