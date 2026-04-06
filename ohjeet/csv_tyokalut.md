# CSV analysis tools

Tools for calculating statistics from CSV files on the command line. All support custom delimiters (`;`).

## Comparison

| tool   | mean | median | grouping | syntax  |
| ------ | ---- | ------ | -------- | ------- |
| csvkit | ✓    | ✓      | ✓        | simple  |
| xsv    | ✓    | ✗      | ✓        | simple  |
| miller | ✓    | ✓      | ✓        | complex |
| duckdb | ✓    | ✓      | ✓        | SQL     |
| q      | ✓    | ✗\*    | ✓        | SQL     |

\*q requires a SQLite extension for median, does not work natively.

## Tools

### csvkit

[GitHub](https://github.com/wireservice/csvkit)

A Python-based collection of CSV utilities. `csvstat` automatically computes all basic statistics (min, max, mean, median, stdev) for all columns in one command.

```sh
csvstat -d ";" data/pyha_rinteet.csv
```

### xsv

[GitHub](https://github.com/BurntSushi/xsv)

Rust-based, straightforward. Does not calculate median.

```sh
xsv stats -d ";" --select pituus_m data/pyha_rinteet.csv
```

### miller (mlr)

[GitHub](https://github.com/johnkerl/miller)

Works like AWK but for CSV files. The most versatile option — supports grouping, calculations and transformations chained together. Best choice for e.g. mean per difficulty level.

```sh
# mean and median across all slopes
mlr --csv --ifs ";" stats1 -a mean,median -f pituus_m data/pyha_rinteet.csv

# grouped by difficulty level
mlr --csv --ifs ";" stats1 -a mean,median -f pituus_m -g vaikeustaso data/pyha_rinteet.csv
```

### duckdb

[GitHub](https://github.com/duckdb/duckdb)

A SQL database that reads CSV files directly without importing. Supports all SQL aggregates including median. Particularly useful if you want to join multiple files together later.

```sh
# mean and median
duckdb -c "SELECT AVG(pituus_m), MEDIAN(pituus_m) FROM read_csv('data/pyha_rinteet.csv', delim=';')"

# grouped by difficulty level
duckdb -c "SELECT vaikeustaso, AVG(pituus_m), MEDIAN(pituus_m) FROM read_csv('data/pyha_rinteet.csv', delim=';') GROUP BY vaikeustaso"
```

### q

[GitHub](https://github.com/harelba/q)

SQL queries directly on CSV files. Familiar syntax for those who know SQL. Median does not work natively.

```sh
q -d ";" -H "SELECT AVG(pituus_m) FROM data/pyha_rinteet.csv"
```
