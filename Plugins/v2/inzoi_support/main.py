"""Required stdio entrypoint. The plugin's work happens in games/inzoi.py."""

from amethyst_plugins import Client

if __name__ == "__main__":
    Client().log("inZOI Support only adds a game handler; there is nothing to run.")
