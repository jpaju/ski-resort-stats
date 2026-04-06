# Ohjeet laskettelukeskuksen rinteiden tietojen hakemiseen

## Tavoite

Hae laskettelukeskuksen rinteiden tiedot netistä ja tallenna ne CSV-tiedostoon alla kuvatun formaatin mukaisesti.

---

## CSV-formaatti

Tiedostonimi: `<keskuksen-nimi>_rinteet.csv` (esim. `levi_rinteet.csv`, `yllas_rinteet.csv`)

Erotin: puolipiste `;` (ei pilkku, koska datassa voi esiintyä pilkkuja)

Sarakkeet:

| sarake            | kuvaus                                                        | esimerkki                                |
| ----------------- | ------------------------------------------------------------- | ---------------------------------------- |
| `alue`            | Rinnealue keskuksen sisällä                                   | `Eturinteet`, `Ylläsjärvi`               |
| `rinteen_numero`  | Rinteen numero jos saatavilla, muuten tyhjä                   | `1`, `7`, `G.2`                          |
| `rinne`           | Rinteen nimi, tyhjä jos rinteellä on vain numero              | `Maailman Cup`, `Piste Palander`         |
| `pituus_m`        | Rinteen pituus metreinä (pelkkä luku)                         | `1500`                                   |
| `vaikeustaso`     | Vaikeustaso suomeksi                                          | `Vihreä`, `Sininen`, `Punainen`, `Musta` |

Vaikeustasot:

- `Vihreä` = erittäin helppo
- `Sininen` = helppo
- `Punainen` = keskivaikea
- `Musta` = vaikea

Jätä pois:

- siirtymäreitit ja yhdysreitit (pituus on tyypillisesti merkitty "siirtymä")
- skinnausreitit
- rinteet joilla ei ole pituustietoa (ellei vaikeustaso ole tiedossa)

---

## Tietojen hakeminen

### 1. panoraama.com (suositeltu — käytä tätä ensin)

Monet suomalaiset hiihtokeskukset käyttävät panoraama.com-palvelua rinnekarttaan. Data löytyy JavaScript-skriptitiedostoista. **Ennen kuin katsot muualta, etsi dataa tosissaan panoraama.com:sta** — mukaan lukien kokeilemalla eri URL-muunnelmia alla kuvatulla tavalla.

**Vaihe 1 — tarkista onko keskus listalla:**

```
https://panoraama.com/website/en/ski-maps/
```

**Vaihe 2 — etsi rinnekarttasivu kokeilemalla yleisiä URL-muotoja:**

```
https://panoraama.com/<keskus>/rinnekartta/rinnekartta.phtml?lang=fin&lev=1000
https://www.panoraama.com/<keskus>/skimaps/rinnekartta.php?list=1
```

**Vaihe 3 — etsi skriptitiedosto rinnekarttasivun lähdekoodista:**

Sivun HTML:ssä on `<script src=`-rivejä jotka viittaavat dataskriptiin. Tyypillisiä polkuja:

```
https://panoraama.com/<keskus>/huolto/hs_scripti.php
https://www.panoraama.com/<keskus>/huolto/<keskus>_scripti.php
https://www.panoraama.com/<keskus>/skimaps/levi_script.php
```

**Esimerkki — Pyhä:**

Pyhän rinnekarttasivu löytyy osoitteesta:
```
https://panoraama.com/pyha/rinnekartta/rinnekartta.phtml?lang=fin&lev=1000
```
Sivun lähdekoodi viittaa skriptiin `../huolto/hs_scripti.php`, josta data haetaan:
```
https://panoraama.com/pyha/huolto/hs_scripti.php
```

**Skriptin dataformaatti:**

Kukin rinne on muodossa:

```javascript
var le_1_nimi = "E.1";
var le_1_pituus = "600 m";
var le_1_extra3 = "Eturinne"; // alue
var le_1_extra4 = "sin"; // värikoodi (tai extra3 voi olla alue ja extra4 väri – tarkista)
```

Värikoodit:

- `vih` → Vihreä
- `sin` → Sininen
- `pun` → Punainen
- `mus` → Musta

Huom: Levillä värikoodi on erillisessä JS-muuttujassa (`le_X_sym`) eikä `extra3`-kentässä.

### 2. Hiihtokeskuksen oma sivusto

Jos panoraama.com ei toimi, hae keskuksen omilta sivuilta:

- Etsi "rinteet", "slopes", "rinnekartta" tai "piste map"
- Tarkista alasivu per rinnealue
- Rinteen pituus löytyy usein muodossa `1200 m` tai `1200/180m` (pituus/korkeusero)

### 3. Muut lähteet

- skiinfo.fi, skiresort.info, snow-forecast.com
- Wikipedia (perustiedot)

---

## Datan validointi

Tarkista aina seuraavat ennen tallennusta. Raportoi epäilyttävät tapaukset käyttäjälle.

### Vaikeustasojen validointi

**Merkki virheestä:** kaikki rinteet samaa vaikeustasoa (esim. kaikki `Sininen`).

Oikea jakauma tyypillisessä suomalaisessa hiihtokeskuksessa:

- Vihreä: 5–20 %
- Sininen: 30–50 %
- Punainen: 25–45 %
- Musta: 5–20 %

Jos jakauma poikkeaa selvästi tästä (esim. 100 % sinisiä), vaikeustasotietoa ei ole täytetty oikein lähteessä. Ilmoita tästä käyttäjälle eikä merkitse dataa luotettavaksi.

### Pituuksien validointi

Epäilyttäviä arvoja:

- Pituus alle 50 m (todennäköisesti virhe tai hissi, ei rinne)
- Pituus yli 5000 m yksittäiselle rinteelle (tarkista onko yhdistelmäreitti)
- Pituus `1` tai `0`

### Puuttuvat tiedot

Jos rinteellä puuttuu pituus tai vaikeustaso, jätä sarake tyhjäksi — älä keksi arvoa.

---

## Esimerkkitulostus

```csv
alue;rinteen_numero;rinne;pituus_m;vaikeustaso
Eturinteet;;E.1;600;Punainen
Eturinteet;;N.1;750;Punainen
Länsirinteet;;G.2;1500;Musta
Ylläsjärvi;1;Maailman Cup;2300;Musta
Ylläsjärvi;2;Vekkulirinne 1;260;Vihreä
```

---

## Raportointimalli

Kun data on haettu, kerro käyttäjälle:

1. **Lähde:** mistä URL:sta data haettiin
2. **Rinteiden määrä:** kuinka monta rinnettä löytyi
3. **Puuttuvat tiedot:** montako rinnettä jäi ilman pituutta / vaikeustasoa
4. **Epäilyttävät havainnot:** esim. "Kaikki Äkäslompolon rinteet merkitty sinisiksi — vaikeustasodata saattaa olla puutteellinen lähteessä"
5. **Uudet rinteet vs. aiempi data:** jos päivität olemassa olevaa tiedostoa, mainitse lisätyt/poistetut/muuttuneet rinteet
