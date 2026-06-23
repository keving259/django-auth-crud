#!/usr/bin/env bash
set -o errexit

# pip install -r requirements.txt # Ya se ejecuta en render

python manage.py collectstatic --no-input

python manage.py migrate