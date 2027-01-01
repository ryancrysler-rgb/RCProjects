#!/bin/sh
cd "$(dirname "$0")" && python3 onepagers.py
for x in "glance.html|TeamCH3 Elite agreement one-pager - DRAFT" "notes.html|TeamCH3 Elite attorney notes one-pager"; do
  h=${x%%|*}; n=${x#*|}; node ../teamflo-onepagers/render.js "$n.pdf" "$h"; pdfinfo "$n.pdf" | grep Pages; pdftoppm -r 110 -png -singlefile "$n.pdf" "$n"; done
