# Finnish ski resort slope data

A collection of slope data from Finnish ski resorts, gathered for statistical analysis.

## Dev setup

Dependencies are managed with uv. The dev environment is configured with Nix flakes and direnv. Run `direnv allow` to get everything set up.

## Results

`STATS.md` contains summary statistics calculated from the data in `data/`. To update the results, run:

```
python generate_stats.py
```

To add or update resorts, edit the CSV files in `data/`. See `docs/how_to_collect_slope_data.md` for instructions.
