"""
═══════════════════════════════════════════════════════════════════════
CrimeWatch — Interactive Database Setup Script
═══════════════════════════════════════════════════════════════════════
Prompts the user to choose a database engine:
  Option A: MySQL / MariaDB (via XAMPP)
  Option B: SQL Server (via SSMS 19)
  Option C: PostgreSQL (via pgAdmin or psql)

After user provides connection details, generates a .env file with
the correct configuration. Preserves existing email settings if present.

Run once: python setup_db.py
═══════════════════════════════════════════════════════════════════════
"""
import os
import sys
import secrets
import string


# ─── Paths ────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(BASE_DIR, '.env')


def generate_secret_key(length=50):
    """Generate a secure Django SECRET_KEY."""
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(chars) for _ in range(length))


def read_existing_env():
    """Read existing .env file and return dict of key=value pairs."""
    existing = {}
    if os.path.exists(ENV_PATH):
        with open(ENV_PATH, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, _, value = line.partition('=')
                    existing[key.strip()] = value.strip()
    return existing


def prompt(message, default=None):
    """Prompt user for input with optional default."""
    if default is not None:
        user_input = input(f"  {message} (default: {default}): ").strip()
        return user_input if user_input else str(default)
    else:
        return input(f"  {message}: ").strip()


def prompt_yes_no(message, default='no'):
    """Prompt user for yes/no with default."""
    suffix = '(Y/n)' if default.lower() == 'yes' else '(y/N)'
    user_input = input(f"  {message} {suffix}: ").strip().lower()
    if not user_input:
        return default.lower() == 'yes'
    return user_input in ('y', 'yes')


def setup_mysql():
    """Collect MySQL/MariaDB connection details."""
    print("\n  ╔══════════════════════════════════════════════╗")
    print("  ║  MySQL / MariaDB (XAMPP) Configuration       ║")
    print("  ╚══════════════════════════════════════════════╝")
    print("\n  ⚠  Ensure that XAMPP MySQL is running.\n")

    db_name = prompt("What is the database name?", "crimewatch_db").lower()
    db_user = prompt("What is the username?", "root")
    db_pass = prompt("What is the password? (leave blank if none)", "")
    db_host = prompt("What is the host?", "127.0.0.1")
    db_port = prompt("What is the port?", "3306")

    return {
        'DB_ENGINE': 'django.db.backends.mysql',
        'DB_NAME': db_name,
        'DB_USER': db_user,
        'DB_PASSWORD': db_pass,
        'DB_HOST': db_host,
        'DB_PORT': db_port,
    }


def setup_sqlserver():
    """Collect SQL Server connection details."""
    print("\n  ╔══════════════════════════════════════════════╗")
    print("  ║  SQL Server (SSMS 19) Configuration          ║")
    print("  ╚══════════════════════════════════════════════╝")
    print("\n  ⚠  Ensure that SQL Server is running.\n")

    db_name = prompt("What is the database name?", "crimewatch_db").lower()
    db_host = prompt("What is the host?", r"localhost\SQLEXPRESS")
    db_port = prompt("What is the port?", "1433")
    odbc_driver = prompt("What ODBC driver will be used?", "ODBC Driver 17 for SQL Server")

    use_win_auth = prompt_yes_no("Will Windows Authentication be used?", "yes")

    config = {
        'DB_ENGINE': 'mssql',
        'DB_NAME': db_name,
        'DB_HOST': db_host,
        'DB_PORT': db_port,
        'DB_ODBC_DRIVER': odbc_driver,
        'DB_USE_WIN_AUTH': str(use_win_auth),
    }

    if use_win_auth:
        config['DB_USER'] = ''
        config['DB_PASSWORD'] = ''
        print("\n  ✅ Windows Authentication enabled — no username/password required.")
    else:
        config['DB_USER'] = prompt("What is the username?")
        config['DB_PASSWORD'] = prompt("What is the password?")

    return config


def setup_postgresql():
    """Collect PostgreSQL connection details."""
    print("\n  ╔══════════════════════════════════════════════╗")
    print("  ║  PostgreSQL Configuration                    ║")
    print("  ╚══════════════════════════════════════════════╝")
    print("\n  ⚠  Ensure that PostgreSQL server is running.\n")

    db_name = prompt("What is the database name?", "crimewatch_db").lower()
    db_host = prompt("What is the host?", "localhost")
    db_port = prompt("What is the port?", "5432")
    db_user = prompt("What is the username?", "postgres")
    db_pass = prompt("What is the password?", "")

    return {
        'DB_ENGINE': 'django.db.backends.postgresql',
        'DB_NAME': db_name,
        'DB_USER': db_user,
        'DB_PASSWORD': db_pass,
        'DB_HOST': db_host,
        'DB_PORT': db_port,
    }


def write_env_file(db_config, existing_env):
    """Generate .env file with database config and defaults."""
    # Preserve existing email/other settings
    email_keys = {k: v for k, v in existing_env.items() if k.startswith('EMAIL_')}

    # Generate secret key if not already set
    secret_key = existing_env.get('SECRET_KEY', generate_secret_key())

    lines = [
        "# ═══════════════════════════════════════════════════════════════",
        "# CrimeWatch — Environment Configuration",
        "# Generated by setup_db.py",
        "# ═══════════════════════════════════════════════════════════════",
        "",
        "# ─── Database Configuration ─────────────────────────────────────",
        f"DB_ENGINE={db_config.get('DB_ENGINE', '')}",
        f"DB_NAME={db_config.get('DB_NAME', '')}",
        f"DB_USER={db_config.get('DB_USER', '')}",
        f"DB_PASSWORD={db_config.get('DB_PASSWORD', '')}",
        f"DB_HOST={db_config.get('DB_HOST', '')}",
        f"DB_PORT={db_config.get('DB_PORT', '')}",
    ]

    # SQL Server specific
    if db_config.get('DB_ODBC_DRIVER'):
        lines.append(f"DB_ODBC_DRIVER={db_config['DB_ODBC_DRIVER']}")
    if db_config.get('DB_USE_WIN_AUTH'):
        lines.append(f"DB_USE_WIN_AUTH={db_config['DB_USE_WIN_AUTH']}")

    lines.extend([
        "",
        "# ─── Django Configuration ────────────────────────────────────────",
        f"SECRET_KEY={secret_key}",
        "DEBUG=True",
        "ALLOWED_HOSTS=localhost,127.0.0.1",
        "",
        "# ─── CORS Configuration ─────────────────────────────────────────",
        "CORS_ALLOWED_ORIGINS=http://localhost:3000",
        "",
        "# ─── JWT Configuration ──────────────────────────────────────────",
        "JWT_ACCESS_TOKEN_LIFETIME=60",
        "JWT_REFRESH_TOKEN_LIFETIME=1440",
        "",
        "# ─── Risk Thresholds ────────────────────────────────────────────",
        "# ⚠️  SACRED — Must match frontend styles/colors/risk.ts",
        "RISK_HIGH_THRESHOLD=70",
        "RISK_MODERATE_THRESHOLD=40",
        "",
        "# ─── Geocoding ──────────────────────────────────────────────────",
        "GEOCODING_API_KEY=your_geocoding_api_key",
        "",
        "# ─── Idempotency ────────────────────────────────────────────────",
        "IDEMPOTENCY_KEY_EXPIRY_HOURS=24",
        "",
        "# ─── API Base URL ───────────────────────────────────────────────",
        "API_BASE_URL=http://localhost:8000",
    ])

    # Preserve email settings
    if email_keys:
        lines.append("")
        lines.append("# ─── Email Configuration (preserved) ─────────────────────────────")
        for k, v in email_keys.items():
            lines.append(f"{k}={v}")

    with open(ENV_PATH, 'w') as f:
        f.write('\n'.join(lines) + '\n')


def try_create_database(db_config):
    """Attempt to create the database if it doesn't exist."""
    engine = db_config.get('DB_ENGINE', '')
    db_name = db_config.get('DB_NAME', '')

    try:
        if 'mysql' in engine:
            import MySQLdb
            conn = MySQLdb.connect(
                host=db_config['DB_HOST'],
                user=db_config['DB_USER'],
                passwd=db_config['DB_PASSWORD'],
                port=int(db_config['DB_PORT']),
            )
            cursor = conn.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            conn.close()
            print(f"\n  ✅ Database '{db_name}' created (or already exists) in MySQL.")

        elif 'postgresql' in engine:
            import psycopg2
            from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
            conn = psycopg2.connect(
                host=db_config['DB_HOST'],
                user=db_config['DB_USER'],
                password=db_config['DB_PASSWORD'],
                port=int(db_config['DB_PORT']),
            )
            conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
            cursor = conn.cursor()
            cursor.execute(f"SELECT 1 FROM pg_database WHERE datname = '{db_name}'")
            if not cursor.fetchone():
                cursor.execute(f'CREATE DATABASE "{db_name}"')
                print(f"\n  ✅ Database '{db_name}' created in PostgreSQL.")
            else:
                print(f"\n  ✅ Database '{db_name}' already exists in PostgreSQL.")
            conn.close()

        elif 'mssql' in engine:
            import pyodbc
            driver = db_config.get('DB_ODBC_DRIVER', 'ODBC Driver 17 for SQL Server')
            use_win_auth = db_config.get('DB_USE_WIN_AUTH', 'False') == 'True'

            if use_win_auth:
                conn_str = f"DRIVER={{{driver}}};SERVER={db_config['DB_HOST']};Trusted_Connection=yes;"
            else:
                conn_str = (
                    f"DRIVER={{{driver}}};SERVER={db_config['DB_HOST']};"
                    f"UID={db_config['DB_USER']};PWD={db_config['DB_PASSWORD']};"
                )
            conn = pyodbc.connect(conn_str, autocommit=True)
            cursor = conn.cursor()
            cursor.execute(f"IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = '{db_name}') CREATE DATABASE [{db_name}]")
            conn.close()
            print(f"\n  ✅ Database '{db_name}' created (or already exists) in SQL Server.")

    except ImportError:
        print(f"\n  ⚠  Database driver not installed. The database will be created during migration.")
        print(f"     Install the required driver before running migrations.")
    except Exception as e:
        print(f"\n  ⚠  Could not auto-create database: {e}")
        print(f"     The database will be created during migration.")


def print_next_steps(db_config):
    """Print instructions based on selected database."""
    engine = db_config.get('DB_ENGINE', '')

    print("\n  ═══════════════════════════════════════════════════")
    print("  ✅ .env file generated successfully!")
    print("  ═══════════════════════════════════════════════════")

    print("\n  📋 Next Steps:\n")

    if 'mysql' in engine:
        print("  1. Ensure XAMPP Apache and MySQL are running")
        print("  2. Install driver: pip install mysqlclient")
    elif 'mssql' in engine:
        print("  1. Ensure SQL Server is running")
        print("  2. Install drivers: pip install mssql-django pyodbc")
    elif 'postgresql' in engine:
        print("  1. Ensure PostgreSQL server is running")
        print("  2. Install driver: pip install psycopg2-binary")

    print("  3. Run migrations:")
    print("       python manage.py add_migration InitialCreate")
    print("       python manage.py update_database")
    print("  4. Create admin user:")
    print("       python manage.py createsuperuser_custom")
    print("  5. Start the server:")
    print("       python manage.py runserver")
    print("\n  📖 Access API documentation at:")
    print("     • Scalar V1:     http://localhost:8000/api/scalar/v1")
    print("     • DRF Browser:   http://localhost:8000/api/django/rest/api")
    print("")


def main():
    """Main setup flow."""
    print("")
    print("  ╔══════════════════════════════════════════════════════════════╗")
    print("  ║          CrimeWatch — Database Setup Wizard                 ║")
    print("  ║          Smart Crime Prediction & Reporting System          ║")
    print("  ╚══════════════════════════════════════════════════════════════╝")
    print("")

    # Step 1: Choose database engine
    print("  Step 1: Choose Database Engine\n")
    print("  Which database engine will be used?\n")
    print("    Option A: MySQL / MariaDB (via XAMPP)")
    print("    Option B: SQL Server (via SSMS 19)")
    print("    Option C: PostgreSQL (via pgAdmin or psql)")
    print("")

    while True:
        choice = input("  Select one option (A, B, or C): ").strip().upper()
        if choice in ('A', 'B', 'C'):
            break
        print("  ❌ Invalid choice. Please enter A, B, or C.")

    # Step 2: Collect database details
    print("\n  Step 2: Provide Database Details")

    if choice == 'A':
        db_config = setup_mysql()
    elif choice == 'B':
        db_config = setup_sqlserver()
    else:
        db_config = setup_postgresql()

    # Step 3: Read existing env and generate new one
    print("\n  Step 3: Generating .env file...")
    existing_env = read_existing_env()
    write_env_file(db_config, existing_env)

    # Step 4: Try to create database
    print("\n  Step 4: Attempting to create database...")
    try_create_database(db_config)

    # Step 5: Print next steps
    print_next_steps(db_config)


if __name__ == '__main__':
    main()
