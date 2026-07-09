# Unicode it GTK

[![AUR Package](https://img.shields.io/aur/version/unicodeit-gtk)](https://aur.archlinux.org/packages/unicodeit-gtk)

This is a GTK input helper for entering symbols via (La)TeX - a simple wrapper around the [unicodeit Python library](https://github.com/svenkreiss/unicodeit).

![Basic screenshot](./screenshots/basic.png)

There is basic completion implemented:

![Basic autocomplete](./screenshots/autocomplete.png)

A benefit of using GTK is that emoji can be entered via "Ctrl+.":

![Emoji screenshot](./screenshots/emoji.png)

## Usage

Simulating input methods is a subtle task, as can be seen in the code of [wtype](https://github.com/atx/wtype). This project provides a `unicodeit-gtk-server`, which launches a GTK application with a hidden window, and a `unicodeit-gtk-activate` executable, which activates the window through [D-Bus](https://www.freedesktop.org/wiki/Software/dbus/). The latter is meant to be bound to a key shortcut, as in

    unicodeit-gtk-activate | wtype -

> [!NOTE]
> Previous versions of this tool were built differently, but I found that this particular method works very reliably for me.

Once the popup is launched, usage is obvious:

* `Escape` hides the window.
* `Enter` pipes the corresponding characters to the stdout of `unicodeit-gtk-activate`.

## Installation

An easy way to install the two executables (`unicodeit-gtk-{server,activate}`) for the current user is via [`pipx`](https://pipx.pypa.io):

    pipx install git+https://github.com/v--/unicodeit-gtk

An alternative is to use [`uv`](https://docs.astral.sh/uv/):

    uv tool install unicodeit-gtk --from git+https://github.com/v--/unicodeit-gtk

The hard prerequisites are a supported version of Python and GTK4.

To shave a hundred-or-so milliseconds from every invocation of `unicodeit-gtk-activate`, this project also provides a native counterpart. It can be installed to `$dest/bin` via [Meson](https://mesonbuild.com/):

    meson setup builddir --prefix=$dest
    meson install -C builddir

> [!TIP]
> An [AUR package](https://aur.archlinux.org/packages/unicodeit-gtk) is available for reference. If you are packaging this for some other package manager, consider using PEP-517 tools as shown in [this PKGBUILD file](https://aur.archlinux.org/cgit/aur.git/tree/PKGBUILD?h=unicodeit-gtk).
