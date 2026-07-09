#include <stdio.h>

#include <gio/gio.h>

int main(int argc, const char *argv[])
{
  if (argc != 1) {
    g_printerr("Usage: unicode-gtk-activate\n");
    return 1;
  }

  GError* error = NULL;
  GDBusConnection *connection = g_bus_get_sync(
    G_BUS_TYPE_SESSION,
    NULL, // GCancellable* cancellable,
    &error
  );

  if (error != NULL) {
    g_printerr("%s\n", error->message);
    g_clear_error(&error);
  }

  g_assert(connection != NULL);
  g_assert(!g_dbus_connection_is_closed(connection));

  GVariant *params = g_variant_new("()");
  GVariantType *reply_type = g_variant_type_new("(bs)");

  GVariant *result = g_dbus_connection_call_sync(
    connection,
    "net.ivasilev.UnicodeItGTK",
    "/net/ivasilev/UnicodeItGTK",
    "net.ivasilev.UnicodeItGTK",
    "Activate",
    params,
    reply_type,
    G_DBUS_CALL_FLAGS_NONE,
    -1, // gint timeout_msec,
    NULL, // GCancellable* cancellable,
    &error
  );

  if (error != NULL) {
    g_printerr("%s\n", error->message);
    g_clear_error(&error);
  }

  g_variant_type_free(reply_type);
  gboolean is_selected = FALSE;

  if (result != NULL) {
    g_variant_get_child(result, 0, "b", &is_selected);

    if (is_selected) {
      gchar *result_string = NULL;
      g_variant_get_child(result, 1, "s", &result_string);
      printf("%s", result_string); // I would use g_print, but it needs a special handler for UTF-8
      g_free(result_string);
    }

    g_variant_unref(result);
  }

  g_dbus_connection_close_sync(
    connection,
    NULL, // GCancellable* cancellable,
    &error
  );

  if (error != NULL) {
    g_printerr("%s\n", error->message);
    g_clear_error(&error);
  }

  g_object_unref(connection);
  return is_selected ? 0 : 1;
}
