import sys

from .gui import UnicodeItApp


def server_cli() -> int:
    app = UnicodeItApp()
    return app.run(sys.argv)
