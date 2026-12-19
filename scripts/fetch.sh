#!/bin/sh
# Download the ISIC Rev.4 and Rev.5 files from the UN Statistics Division (frozen snapshot).
set -eu
cd "$(dirname "$0")/../archive"
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
B="https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text"
curl -sSf -A "$UA" -o ISIC_Rev_4_english_structure.txt "$B/ISIC_Rev_4_english_structure.Txt"
curl -sSf -A "$UA" -o ISIC_Rev_5_english_structure.xlsx "$B/ISIC_Rev_5_english_structure.xlsx"
curl -sSf -A "$UA" -o ISIC5_Exp_Notes_11Mar2024.xlsx "$B/ISIC5_Exp_Notes_11Mar2024.xlsx"
shasum -a 256 ISIC_* ISIC5_* > SHA256SUMS
