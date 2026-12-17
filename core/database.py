
import mysql.connector
from getpass import getpass


_mysql_password = None


def get_connection():
    global _mysql_password

    if _mysql_password is None:
        _mysql_password = getpass("MySQL parolanız: ")

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password=_mysql_password,
            database="akilli_geri_donusum"
        )

        return connection

    except mysql.connector.Error:
        _mysql_password = None
        raise
