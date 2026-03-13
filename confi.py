import os

DB_HOST = os.environ.get("MYSQLHOST") or os.environ.get("DB_HOST", "localhost")
DB_USER = os.environ.get("MYSQLUSER") or os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("MYSQLPASSWORD") or os.environ.get("DB_PASSWORD", "")
DB_NAME = os.environ.get("MYSQLDATABASE") or os.environ.get("DB_NAME", "railway")
DB_PORT = int(os.environ.get("MYSQLPORT") or os.environ.get("DB_PORT", 3306))
