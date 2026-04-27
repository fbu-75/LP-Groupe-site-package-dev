from datetime import datetime
import psycopg2
from sqlalchemy import create_engine
import config_file as conf

# ########################################################
# ################       DB connection  #################
# ########################################################
connection_db = None
cursor = None
current_db = ''
uri_sqlAlchimy = ''
engine = None


def get_config_object():
    return conf.get_config_object()

def get_all_db_connection() -> list:
    conf.read()
    l_conn = []
    for n in get_config_object().items():
        if str(n[0]).startswith('CONN_DB'):
            l_conn.append(n[0])
    return l_conn


def check_db_date() -> bool:
    conf.read()
    live_app = get_config_object()['LIVE_APP']
    date_t = live_app['date']
    date_format = "%Y/%m/%d"
    date_obj = datetime.strptime(date_t, date_format)
    # Get today date
    date_du_jour = datetime.today()
    if date_obj < date_du_jour:
        print('ERROR : Data Base obsolete, please contact administrator !')
        return False
    return True


def get_connection(db_section):
    global current_db, uri_sqlAlchimy
    conf.read()
    db_config = get_config_object()[db_section]
    connection = psycopg2.connect(
        host=db_config['host'],
        database=db_config['database'],
        user=db_config['user'],
        password=db_config['password'],
        port=db_config['port'],
        options="-c client_encoding=UTF8"
    )
    uri_sqlAlchimy = (
        f"postgresql+psycopg2://{db_config['user']}:{db_config['password']}"
        f"@{db_config['host']}:{db_config['port']}/{db_config['database']}"
    )
    current_db = db_section
    return connection


def set_connection(db_section):
    global connection_db, cursor
    if connection_db is not None:
        connection_db.close()
        connection_db = None
        cursor = None
    connection_db = get_connection(db_section)


def get_db_instance():
    if connection_db is None:
        set_connection(current_db)
    return connection_db


def get_engine():
    global engine
    if connection_db is None:
        set_connection(current_db)
    if engine is None:
        engine = create_engine(uri_sqlAlchimy)
    return engine


def get_cursor():
    global cursor
    if cursor is None:
        cursor = get_db_instance().cursor()
    return cursor
