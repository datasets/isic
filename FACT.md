# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
for f in ('data/isic-rev4.csv','data/isic-rev5.csv'):
    r=list(csv.DictReader(open(f))); print(f, len(r), collections.Counter(x['level'] for x in r))
r=list(csv.DictReader(open('data/isic-rev5.csv')))
print(collections.Counter(x['section'] for x in r if x['level']=='class').most_common(3))
PY
```

Expected: Rev.4 766 codes = 21 sections, 88 divisions, 238 groups, 419 classes. Rev.5 830 = 22, 87, 258, 463. Manufacturing (C) 141 classes in Rev.5. Rev.4 K = Rev.5 L = Financial and insurance activities. Rev.5 structure endorsed by UNSC 54th session (2023); explanatory notes file dated 11 March 2024. Rev.4 published 2008.
