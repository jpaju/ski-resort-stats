from pathlib import Path
import pandas as pd

DATA_DIR = Path("data")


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


def overall_stats(df: pd.DataFrame) -> pd.Series:
    result = df["pituus_m"].agg(["count", "mean", "median"])
    result[["mean", "median"]] = round_to_int(result[["mean", "median"]])
    return result


def stats_by_difficulty(df: pd.DataFrame) -> pd.DataFrame:
    result = df.groupby("vaikeustaso")["pituus_m"].agg(["count", "mean", "median"])
    return format_stats(result)


def main():
    all_data = load_all_resorts()
    for name, group in all_data.groupby("keskus"):
        print(f"\n{name}")
        print(stats_by_difficulty(group))
        print(f"\nYhteensä: {overall_stats(group).to_dict()}")


if __name__ == "__main__":
    main()
