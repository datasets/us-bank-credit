"""Build weekly assets and liabilities of all US commercial banks since 1973 from the Federal Reserve's H.8 release
(Assets and Liabilities of Commercial Banks in the United States), data package
https://www.federalreserve.gov/releases/h8/data/FRB_h8_xml.zip (SDMX XML). Seasonally adjusted Wednesday levels,
millions of US dollars. Writes data/bank-credit.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www.federalreserve.gov/releases/h8/data/FRB_h8_xml.zip"
FRB = "{http://www.federalreserve.gov/structure/compact/common}"
# H.8 series (all commercial banks, weekly, seasonally adjusted, levels) -> column
SERIES = {
    "B1001NCBA": "bank_credit", "B1002NCBA": "securities", "B1020NCBA": "loans_and_leases",
    "B1023NCBA": "commercial_industrial_loans", "B1026NCBA": "real_estate_loans", "B1029NCBA": "consumer_loans",
    "B1048NCBA": "cash_assets", "B1151NCBA": "total_assets", "B1058NCBA": "deposits",
    "B1072NCBA": "large_time_deposits", "B3094NCBA": "borrowings", "B1152NCBA": "total_liabilities",
}


def main():
    zdata = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=300).read()
    xml = zipfile.ZipFile(io.BytesIO(zdata)).open("H8_data.xml")
    vals, found = {}, set()
    for _, el in ET.iterparse(xml):
        if el.tag.endswith("}Series"):
            a = el.attrib
            col = SERIES.get(a.get("SERIES_NAME"))
            if col:
                assert (a["BG"], a["FREQ"], a["SA"], a["H8_UNITS"], a["UNIT_MULT"]) == ("CB", "19", "SA", "LEVEL", "1000000"), a
                found.add(col)
                for o in el.iter(FRB + "Obs"):
                    if o.get("OBS_STATUS") == "A":
                        vals.setdefault(o.get("TIME_PERIOD"), {})[col] = f"{float(o.get('OBS_VALUE')):.1f}"
            el.clear()
    assert found == set(SERIES.values()), set(SERIES.values()) - found
    dates = sorted(vals)
    assert dates[0] == "1973-01-03" and len(dates) > 2800, (dates[0], len(dates))
    cols = list(SERIES.values())
    with open(ROOT / "data" / "bank-credit.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date"] + cols)
        for d in dates:
            w.writerow([d] + [vals[d].get(c, "") for c in cols])
    print(f"{len(dates)} weeks, {dates[0]} to {dates[-1]}")


if __name__ == "__main__":
    main()
