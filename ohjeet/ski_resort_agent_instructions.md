# Instructions for collecting ski resort slope data

## Goal

Fetch slope data for a ski resort from the web and save it to a CSV file in the format described below.

---

## CSV format

Filename: `<resort-name>_rinteet.csv` (e.g. `levi_rinteet.csv`, `yllas_rinteet.csv`)

Delimiter: semicolon `;` (not comma, as commas may appear in the data)

Columns:

| column           | description                                          | example                                  |
| ---------------- | ---------------------------------------------------- | ---------------------------------------- |
| `alue`           | Slope area within the resort                         | `Eturinteet`, `Ylläsjärvi`               |
| `rinteen_numero` | Slope number if available, otherwise empty           | `1`, `7`, `G.2`                          |
| `rinne`          | Slope name, empty if the slope only has a number     | `Maailman Cup`, `Piste Palander`         |
| `pituus_m`       | Slope length in meters (number only)                 | `1500`                                   |
| `vaikeustaso`    | Difficulty level in Finnish                          | `Vihreä`, `Sininen`, `Punainen`, `Musta` |

Difficulty levels:

- `Vihreä` = very easy
- `Sininen` = easy
- `Punainen` = intermediate
- `Musta` = difficult

Exclude:

- transfer and connector routes (length is typically marked as "siirtymä")
- ski touring routes
- slopes with no length data (unless difficulty level is known)

---

## Fetching data

### 1. panoraama.com (recommended — use this first)

Many Finnish ski resorts use panoraama.com for their slope maps. The data is found in JavaScript script files. **Before looking elsewhere, search panoraama.com thoroughly** — including trying different URL variations as described below.

**Step 1 — check if the resort is listed:**

```
https://panoraama.com/website/en/ski-maps/
```

**Step 2 — find the slope map page by trying common URL patterns:**

```
https://panoraama.com/<resort>/rinnekartta/rinnekartta.phtml?lang=fin&lev=1000
https://www.panoraama.com/<resort>/skimaps/rinnekartta.php?list=1
```

**Step 3 — find the script file in the slope map page source:**

The page HTML contains `<script src=` lines pointing to the data script. Typical paths:

```
https://panoraama.com/<resort>/huolto/hs_scripti.php
https://www.panoraama.com/<resort>/huolto/<resort>_scripti.php
https://www.panoraama.com/<resort>/skimaps/levi_script.php
```

**Example — Pyhä:**

The Pyhä slope map page is at:
```
https://panoraama.com/pyha/rinnekartta/rinnekartta.phtml?lang=fin&lev=1000
```
The page source references the script `../huolto/hs_scripti.php`, from which the data is fetched:
```
https://panoraama.com/pyha/huolto/hs_scripti.php
```

**Script data format:**

Each slope is defined as:

```javascript
var le_1_nimi = "E.1";
var le_1_pituus = "600 m";
var le_1_extra3 = "Eturinne"; // area
var le_1_extra4 = "sin"; // color code (or extra3 may be area and extra4 color — verify)
```

Color codes:

- `vih` → Vihreä
- `sin` → Sininen
- `pun` → Punainen
- `mus` → Musta

Note: at Levi the color code is in a separate JS variable (`le_X_sym`) rather than in the `extra3` field.

### 2. Resort's own website

If panoraama.com does not work, fetch from the resort's own site:

- Look for "rinteet", "slopes", "rinnekartta" or "piste map"
- Check subpages per slope area
- Slope length is often found in the format `1200 m` or `1200/180m` (length/vertical drop)

### 3. Other sources

- skiinfo.fi, skiresort.info, snow-forecast.com
- Wikipedia (basic info)

---

## Data validation

Always check the following before saving. Report suspicious cases to the user.

### Difficulty level validation

**Sign of an error:** all slopes have the same difficulty level (e.g. all `Sininen`).

Expected distribution in a typical Finnish ski resort:

- Vihreä: 5–20 %
- Sininen: 30–50 %
- Punainen: 25–45 %
- Musta: 5–20 %

If the distribution deviates significantly from this (e.g. 100 % Sininen), the difficulty data has not been filled in correctly in the source. Inform the user and do not mark the data as reliable.

### Length validation

Suspicious values:

- Length under 50 m (likely an error or a lift, not a slope)
- Length over 5000 m for a single slope (check if it is a combined route)
- Length `1` or `0`

### Missing data

If a slope is missing length or difficulty level, leave the column empty — do not make up a value.

---

## Example output

```csv
alue;rinteen_numero;rinne;pituus_m;vaikeustaso
Eturinteet;;E.1;600;Punainen
Eturinteet;;N.1;750;Punainen
Länsirinteet;;G.2;1500;Musta
Ylläsjärvi;1;Maailman Cup;2300;Musta
Ylläsjärvi;2;Vekkulirinne 1;260;Vihreä
```

---

## Reporting

After fetching the data, report to the user:

1. **Source:** which URL the data was fetched from
2. **Slope count:** how many slopes were found
3. **Missing data:** how many slopes are missing length / difficulty level
4. **Suspicious findings:** e.g. "All slopes at Äkäslompolo marked as Sininen — difficulty data may be incomplete in the source"
5. **New vs. existing data:** if updating an existing file, mention added / removed / changed slopes
