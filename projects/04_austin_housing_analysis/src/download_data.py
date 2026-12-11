"""Download the Austin housing dataset from the original project repository."""
from pathlib import Path
from urllib.request import urlretrieve

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DESTINATION = DATA_DIR / "austinHousingData.csv"
SOURCE_URL = (
    "https://raw.githubusercontent.com/JCruzSus/austin_housing_analysis/"
    "main/austin-housing-analysis/data/austinHousingData.csv"
)

def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Downloading dataset to {DESTINATION} ...")
    urlretrieve(SOURCE_URL, DESTINATION)
    print(f"Downloaded {DESTINATION.stat().st_size:,} bytes.")

if __name__ == "__main__":
    main()
