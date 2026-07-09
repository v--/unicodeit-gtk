project(
    'unicodeit-gtk',
    'c',
    version: run_command(['python', '-c', 'import tomllib; print(tomllib.load(open("pyproject.toml", "rb"))["project"]["version"])'], check: true).stdout().strip()
)

executable(
  'unicodeit-gtk-activate',
  sources: ['src/client/activate.c'],
  dependencies: [dependency('gio-2.0')],
  install: true,
)
