import sys

from gi.repository import Gio, GLib


def activate() -> int:
    bus = Gio.bus_get_sync(Gio.BusType.SESSION, None)
    proxy = Gio.DBusProxy.new_sync(
        connection=bus,
        flags=Gio.DBusProxyFlags.NONE,
        info=None,
        name='net.ivasilev.UnicodeItGTK',
        object_path='/net/ivasilev/UnicodeItGTK',
        interface_name='net.ivasilev.UnicodeItGTK',
    )

    try:
        result = proxy.call_sync(
            method_name='Activate',
            parameters=GLib.Variant('()', ()),
            flags=Gio.DBusCallFlags.NONE,
            timeout_msec=-1,
        )
    except GLib.Error as err:
        raise SystemExit(str(err)) from err

    if result.get_child_value(0).get_boolean():
        sys.stdout.write(result.get_child_value(1).get_string())
        return 0

    return 1


def client_cli() -> int:
    if len(sys.argv) != 1:
        raise SystemExit('Usage: unicode-it-activate')

    return activate()
