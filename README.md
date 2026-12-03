# Calibre Project

This repository contains the DeACSM Calibre plugin compatibility update for Windows 11 and Calibre 9.

## Update contents

- Plugin version marker: **0.0.17**
- Replaces the three uses of Calibre's temporary_file(...).name with a helper that creates and immediately closes a temporary-file descriptor.
- Adds plugin/tempfiles.py.
- Updates module_id.txt so an existing installation re-extracts the bundled Python dependencies after upgrading.

The source change is recorded in patches/Calibre9-Windows11.patch. The original DeACSM 0.0.16 installable archive was supplied separately and used as the basis for the updated local package.

## Installation

In Calibre, use **Preferences → Plugins → Load plugin from file** and select the updated DeACSM ZIP package. Restart Calibre after installation.

## Validation status

The updated Python files passed syntax compilation and the temporary-file helper was checked for .blob, .epub, and .pdf paths. A full Windows 11 / Calibre 9 runtime test has not yet been performed.
