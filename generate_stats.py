from datetime import date
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data")
OUTPUT_FILE = Path("STATS.md")
DIFFICULTY_ORDER = ["Vihreä", "Sininen", "Punainen", "Musta"]
COLUMN_NAMES = {
    "count": "Rinteitä",
    "mean": "Keskipituus (m)",
    "median": "Mediaanipituus (m)",
}


def load_all_resorts() -> pd.DataFrame:
    frames = []
    for path in sorted(DATA_DIR.glob("*.csv")):
        df = pd.read_csv(path, sep=";")
        df["keskus"] = path.stem.replace("_slopes", "").capitalize()
        frames.append(df[["keskus", "pituus_m", "vaikeustaso"]])
    return pd.concat(frames)


def round_to_int(series: pd.Series) -> pd.Series:
    return series.round(0).astype(int)


def format_stats(df: pd.DataFrame) -> pd.DataFrame:
    df["mean"] = round_to_int(df["mean"])
    df["median"] = round_to_int(df["median"])
    return df


def overall_stats(df: pd.DataFrame) -> pd.DataFrame:
    result = df["pituus_m"].agg(["count", "mean", "median"]).to_frame().T
    result.index = pd.Index(["**Yhteensä**"], name="Vaikeustaso")
    return format_stats(result)


def stats_by_difficulty(df: pd.DataFrame) -> pd.DataFrame:
    result = df.groupby("vaikeustaso")["pituus_m"].agg(["count", "mean", "median"])
    result = result.reindex(DIFFICULTY_ORDER).dropna(how="all")
    result.index.name = "Vaikeustaso"
    return format_stats(result)


def resort_stats(df: pd.DataFrame) -> pd.DataFrame:
    by_difficulty = stats_by_difficulty(df)
    totals = overall_stats(df)
    combined = pd.concat([by_difficulty, totals])
    combined.columns = [COLUMN_NAMES[c] for c in combined.columns]
    return combined


def summary_table(all_data: pd.DataFrame) -> pd.DataFrame:
    result = all_data.groupby("keskus")["pituus_m"].agg(["count", "mean", "median"])
    result = format_stats(result)
    result.index.name = "Keskus"
    result.columns = [COLUMN_NAMES[c] for c in result.columns]
    return result


def render_markdown(all_data: pd.DataFrame) -> str:
    lines = [
        "# Rinnetilastot",
        "",
        f"*Luotu: {date.today().strftime('%-d.%-m.%Y')}*",
        "",
        "## Yhteenveto",
        "",
        summary_table(all_data).to_markdown(),
        "",
    ]
    for name, group in all_data.groupby("keskus"):
        lines.append(f"## {name}")
        lines.append("")
        lines.append(resort_stats(group).to_markdown())
        lines.append("")
    return "\n".join(lines)


def main():
    all_data = load_all_resorts()
    md = render_markdown(all_data)
    OUTPUT_FILE.write_text(md)
    print(md)


if __name__ == "__main__":
    main()
