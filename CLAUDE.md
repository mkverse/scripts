# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Purpose

A personal collection of standalone utility scripts. Each script is self-contained and runnable directly. There is no build system, test suite, or shared library — scripts are meant to be invoked directly from the command line.

## Structure

Scripts are organized by language under top-level folders (`python/`, `bash/`, `javascript/`, `powershell/`). Each folder has its own `README.md` describing the scripts it contains and their usage.

## Adding Scripts

- Place new scripts in the appropriate language folder.
- Document each script in that folder's `README.md` with its dependencies and usage examples.
- Scripts should require no installation beyond their language runtime (prefer standard library; if third-party packages are needed, add a `requirements.txt` to the folder).
- Scripts should be directly executable (`#!/usr/bin/env python3`, etc.) and handle `--help` or print usage when invoked with no arguments.

## Running Python Scripts

Python 3.6+ required. No virtual environment is set up by default.

```bash
python python/srt_merge.py input.srt [output.srt]
```

If a script has dependencies:
```bash
pip install -r python/requirements.txt
```

## PATH Setup

Scripts can be added to `PATH` for convenient global use:

```bash
export PATH="$PATH:$HOME/scripts/python"
export PATH="$PATH:$HOME/scripts/bash"
```
