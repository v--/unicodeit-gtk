import sys


if sys.version_info < (3, 12):
    from typing_extensions import override
else:
    from typing import override

from gi.repository import Adw, Gio, GLib

from .window import UnicodeItWindow


DBUS_INTERFACE = """<node>
  <error name="net.ivasilev.UnicodeItGTK.LockError">
  </error>

  <interface name="net.ivasilev.UnicodeItGTK">
    <method name="Activate">
      <arg direction="out" name="is_selected" type="b"/>
      <arg direction="out" name="string" type="s"/>
    </method>
  </interface>
</node>"""


class UnicodeItApp(Adw.Application):
    window: UnicodeItWindow | None
    invocation: Gio.DBusMethodInvocation | None

    def __init__(self) -> None:
        super().__init__(application_id='net.ivasilev.UnicodeItGTK')
        self.window = None
        self.invocation = None

        self.set_accels_for_action('win.minimize', ['Escape'])

    @override
    def do_activate(self) -> None:
        self.window = UnicodeItWindow(application=self)
        self.window.connect('submit', self.on_submit)
        self.window.connect('cancel', self.on_cancel)

        if conn := self.get_dbus_connection():
            for interface in Gio.DBusNodeInfo.new_for_xml(DBUS_INTERFACE).interfaces:
                conn.register_object_with_closures2(
                    object_path='/net/ivasilev/UnicodeItGTK',
                    interface_info=interface,
                    method_call_closure=self.dbus_callback,
                )

    def dbus_callback(
        self,
        connection: Gio.DBusConnection,
        sender: str,
        object_path: str,
        interface_name: str,
        method_name: str,
        params: GLib.Variant,
        invocation: Gio.DBusMethodInvocation,
    ) -> None:
        if self.window is None:
            invocation.return_dbus_error('net.ivasilev.UnicodeItGTK.LockError', 'The window has not yet been initialized')
            return

        if self.invocation:
            invocation.return_dbus_error('net.ivasilev.UnicodeItGTK.LockError', 'Another invocation is already processing')
            return

        self.invocation = invocation
        self.window.activate()

    def on_submit(self, window: UnicodeItWindow, value: str) -> None:
        if self.invocation:
            self.invocation.return_value(GLib.Variant('(bs)', [True, value]))
            self.invocation = None

    def on_cancel(self, window: UnicodeItWindow) -> None:
        if self.invocation:
            self.invocation.return_value(GLib.Variant('(bs)', [False, '']))
            self.invocation = None
