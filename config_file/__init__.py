import base64
import os
from configparser import ConfigParser
from pathlib import Path
import urllib3

# path_file_config = f'{Path.home()}/.pd360/config_api_harmada.ini'
FILE_DIRECTORY_KEY = 'FILE_DIRECTORY'
path_file_config = ''

"""
Initiate config file
"""
config_object = ConfigParser()
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
ENVIRONNEMENTS = { 'PROD':'APIHARMADA_PROD',
                   'REC': 'APIHARMADA_REC',
                   'DEV': 'APIHARMADA_DEV',
                }

def get_config_object():
    return config_object


def read():
    if path_file_config == '':
        print('Config object not init, please use init_config(path_config_file_in) !')
        return
    config_object.read(path_file_config)


def init_config(path_config_file_in):
    global path_file_config
    # Write the above sections to config.ini file
    path_file_config = path_config_file_in
    if not os.path.exists(path_file_config):
        os.mkdir(f'{Path.home()}/.pd360')
        config_object["USERINFO"] = {
            "user": os.getlogin()
        }
        with open(path_file_config, 'w') as conf:
            config_object.write(conf)
        return False
    else:
        return True


def set_hashed_password(new_value):
    config_object.read(path_file_config)
    config_object["APP_PWD"] = {"hashed_passwd": new_value}
    # Write in file
    with open(path_file_config, "w") as configfile:
        config_object.write(configfile)


def get_hashed_password() -> str:
    config_object.read(path_file_config)
    passw_d = config_object.get('APP_PWD', 'hashed_passwd')
    return passw_d


def get_view_id_harmada(asset_view) -> str:
    config_object.read(path_file_config)
    view_id_conf = config_object.get('VIEW_HARMADA_PROD', asset_view)
    return view_id_conf


def get_exclude_community_list_id() -> list:
    config_object.read(path_file_config)
    str_l = config_object.get('DATABASE', 'exclude_community_list')
    if len(str_l) > 0:
        return [s.strip() for s in str_l.split(",")]


def get_exclude_domain_list_id() -> list:
    config_object.read(path_file_config)
    str_l = config_object.get('DATABASE', 'exclude_domain_list')
    if len(str_l) > 0:
        return [s.strip() for s in str_l.split(",")]


def get_api_key(environnement = ENVIRONNEMENTS['PROD']):
    config_object.read(path_file_config)
    return config_object.get(environnement, 'api_key')


def get_api_secret_key(environnement = ENVIRONNEMENTS['PROD']):
    config_object.read(path_file_config)
    return config_object.get(environnement, 'api_secret')


# not use as longer
def gen_key_authent(environnement = ENVIRONNEMENTS['PROD']):
    if path_file_config == '':
        print(f'Please, define keys in your config file {path_file_config}')
        return

    key_token = f'{get_api_key(environnement)}:{get_api_secret_key(environnement)}'
    key_token_bytes = key_token.encode('ascii')
    key_token_bytes_base64 = base64.b64encode(key_token_bytes)
    return key_token_bytes_base64.decode('ascii')


def gen_key_authent_param(api_key_in, api_secret_in):
    if path_file_config == '':
        print(f'Please, define keys in your config file {path_file_config}')
        return

    key_token = f'{api_key_in}:{api_secret_in}'
    key_token_bytes = key_token.encode('ascii')
    key_token_bytes_base64 = base64.b64encode(key_token_bytes)
    return key_token_bytes_base64.decode('ascii')


def get_csv_harmada_adoption_path() -> str:
    config_object.read(path_file_config)
    return config_object.get(FILE_DIRECTORY_KEY, 'cvs_file_adoption_repository')


def get_url_token(environnement = ENVIRONNEMENTS['PROD']) -> str:
    config_object.read(path_file_config)
    return config_object.get(environnement, 'url_token')

def get_api_harmada_base(environnement = ENVIRONNEMENTS['PROD']) -> str:
    config_object.read(path_file_config)
    return config_object.get(environnement, 'url_api_harmada_base')

def get_api_harmada_core(environnement = ENVIRONNEMENTS['PROD']) -> str:
    config_object.read(path_file_config)
    return config_object.get(environnement, 'url_api_harmada_v2')

def get_api_harmada_import(environnement = ENVIRONNEMENTS['PROD']) -> str:
    config_object.read(path_file_config)
    return config_object.get(environnement, 'url_api_import_harmada_v1')

def get_str_object(section, key) -> str:
    config_object.read(path_file_config)
    return config_object.get(section, key)