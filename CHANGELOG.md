# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

* Fix implicit concatenation in lazy module list.

## 2.0.0 - 2026-07-11

* Send text through D-Bus instead of trying to process virtual input.

## 1.3.8 - 2026-07-08

* Minor packaging changes.

## 1.3.7 - 2026-05-07

* Fix inability of PyGObject to initialize.
* Fix autocompletion breaking the entire GUI.

## 1.3.6 - 2026-05-06

* Maintenance.

## 1.3.5 - 2026-05-05

* Maintenance.

## 1.3.4 - 2026-03-25

* Fix new lint and typing errors.

## 1.3.3 - 2026-03-25

* Relax dependency versions.

## 1.3.2 - 2026-03-11

* Force minimal window height.

## 1.3.1 - 2026-02-24

* Use uv-build.

## 1.3.0 - 2026-02-23

* Fix minimization of one-shot command.
* Update dependencies.
* Migrate to uv from poetry.

## 1.2.6 - 2025-10-28 (I somehow skipped 1.2.5)

* Revise `pyproject.toml` to conform with modern standards (e.g. PEP 508).
* Update dependencies.

## 1.2.4 - 2025-07-16

* Avoid circular imports.

## 1.2.3 - 2025-07-16

* Expose executable scripts.
* Update dependencies.

## 1.2.2 - 2023-10-28

* Use GTK CSS for styling.

## 1.2.1 - 2023-10-26

* Revert to using setproctitle.

## 1.2.0 - 2023-10-26

* Restructure the application.

## 1.1.0 - 2023-10-06

* Make the layout compatible with completion.
* Add a daemon.

## 1.0.0 - 2023-10-05

* Initial release.
