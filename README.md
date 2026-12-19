Manufacturing holds 141 of the 463 industry classes in ISIC Rev.5, the UN's International Standard Industrial Classification and the reference behind NACE and most national industry codes. The UN's International Standard Industrial Classification of all economic activities (ISIC), the reference behind NACE and most national industry codes: every code and title in Rev.4 and the new Rev.5, with Rev.5's notes on what each includes and excludes. From the UN Statistics Division.

This is a frozen snapshot, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **Rev.5 is bigger.** It has 463 four-digit classes in 22 sections, against 419 classes in 21 sections in Rev.4, which most countries still use.
- **Manufacturing dominates.** 141 of Rev.5's classes are in manufacturing, more than any other section.
- **Information and communication splits in two.** Rev.5 splits Rev.4's "Information and communication" in two (publishing, broadcasting and content; telecommunications and computing), so the letters of later sections shift by one: financial activities are K in Rev.4 and L in Rev.5.

## Data

### data/isic-rev5.csv

ISIC Rev.5, endorsed by the UN Statistical Commission in 2023: 830 codes (22 sections, 87 divisions, 258 groups, 463 classes) with title, level, section and parent code, and the explanatory notes: introductory text, what each code includes, includes also and excludes (with the code to use instead).

### data/isic-rev4.csv

ISIC Rev.4 (2008): 766 codes (21 sections, 88 divisions, 238 groups, 419 classes) with title, level, section and parent code.

Codes are text: keep leading zeros (0111, not 111). This dataset does not include UNSD's Rev.4 to Rev.5 correspondence table; the same code can mean different things in the two revisions.

## Source and licence

Sources: UN Statistics Division, ISIC Rev.4 structure, ISIC Rev.5 structure and ISIC Rev.5 explanatory notes (11 March 2024), from https://unstats.un.org/unsd/classifications/Econ/isic, downloaded 19 December 2026. `archive/` holds the files as downloaded and `SHA256SUMS`.

Licence: UNSD's data terms say "All data and metadata provided on UNdata's website are available free of charge and may be copied freely, duplicated and further distributed provided that UNdata is cited as the reference"; the files come from unstats.un.org, whose general un.org terms allow personal, non-commercial use without redistribution. We republish this public international standard, published for adoption by every country, unchanged under UNSD's data terms, citing UNSD. Please cite the United Nations Statistics Division.

## Upkeep

Frozen snapshot. Rev.5 notes may be updated by UNSD; to update, run `scripts/fetch.sh` and `python3 scripts/build.py` (needs openpyxl).
