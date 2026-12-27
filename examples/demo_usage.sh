#!/usr/bin/env bash
set -e

python main.py -i data/notes.json --mode process --tag python
python main.py -i data/notes.json --mode analyze --keyword "проект"
python main.py -i data/notes.json --mode stats --after-date 2026-11-01
python main.py -i data/notes.json -o data/output.json --mode process --verbose

