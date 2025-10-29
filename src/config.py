import configparser
import os
import sys

from src import printcolors as pc

try:
    _config = configparser.ConfigParser(interpolation=None)
    _config.read("config/credentials.ini")
except FileNotFoundError:
    pc.printout('Error: file "config/credentials.ini" not found!\n', pc.RED)
    sys.exit(0)
except Exception as e:
    pc.printout("Error: {}\n".format(e), pc.RED)
    sys.exit(0)


def get_username() -> str:
    """

    :return:
    """
    try:
        username = _config["Credentials"]["username"]

        if len(username) == 0:
            pc.printout(
                'Error: "username" field cannot be blank in "config/credentials.ini"\n',
                pc.RED,
            )
            sys.exit(0)

        return username
    except KeyError:
        pc.printout(
            'Error: missing "username" field in "config/credentials.ini"\n', pc.RED
        )
        sys.exit(0)


def get_password() -> str:
    """

    :return:
    """
    try:
        password = _config["Credentials"]["password"]

        if len(password) == 0:
            pc.printout(
                'Error: "password" field cannot be blank in "config/credentials.ini"\n',
                pc.RED,
            )
            sys.exit(0)

        return password
    except KeyError:
        pc.printout(
            'Error: missing "password" field in "config/credentials.ini"\n', pc.RED
        )
        sys.exit(0)


def get_hiker_token() -> str | None:
    """

    :return:
    """
    return _config["Credentials"].get("hikerapi_token") or os.getenv("HIKERAPI_TOKEN")
