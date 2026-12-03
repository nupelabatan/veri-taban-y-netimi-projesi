import mysql.connector
from getpass import getpass


def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=getpass("MySQL parolanız: "),
        database="akilli_geri_donusum"
    )

    return connection
