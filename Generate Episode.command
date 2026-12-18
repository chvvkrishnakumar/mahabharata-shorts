#!/bin/zsh
cd "$(dirname "$0")" || exit 1
if ! .venv/bin/python -B daily.py --episode --choose-format --open; then
    read -r "?Check the message above. Press Return to close."
    exit 1
fi
