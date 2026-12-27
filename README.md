Deposits at US commercial banks jumped by $4.8 trillion, more than a third, between February 2020 and April 2022, a rise usually put down to pandemic relief payments and the Federal Reserve's asset purchases. Then they fell year on year for the first time since 1994: they shrank by about $270 billion in the two weeks after Silicon Valley Bank failed in March 2023 and bottomed out at $17.2 trillion that April, before climbing back to $20 trillion by December 2026. This dataset gives the weekly deposits, loans, securities and total assets of all US commercial banks since 1973, from the Federal Reserve's H.8 release.

## What stands out

- **Banks borrowed heavily when deposits ran**: their borrowings rose from $2.0 trillion to $2.5 trillion in the two weeks after 8 March 2023.
- **Banks lend out less of their deposits than in 2000**: loans were about 71% of deposits in 1973 and 99% in 2000, and near that again in late 2008. They fell to 60% at the end of 2021 and were 72% in December 2026, much as in the 1970s.
- **Year-on-year falls in deposits are rare**: before 2022 the last came in 1993 and 1994. Loans fell in 1975-76, 1991-93, for a few weeks in 2002, in 2009-11 after the financial crisis, and in 2021.

## Data

- `data/bank-credit.csv`: one row per week, from the week ending 3 January 1973: bank credit and its parts (securities; loans and leases, including commercial and industrial, real estate and consumer loans), cash assets, total assets, deposits (including large time deposits), borrowings and total liabilities of all commercial banks in the US, in millions of dollars.

The figures are seasonally adjusted levels as of close of business each Wednesday, estimated by the Fed mostly from a sample of banks' weekly reports and benchmarked to their quarterly Call Reports; the Fed revises past weeks when new benchmarks arrive. They cover domestically chartered banks and foreign-related institutions: US branches and agencies of foreign banks and Edge Act and agreement corporations. Amounts are in current dollars, not adjusted for inflation. Changes in accounting rules and in the set of banks reporting can cause jumps in the levels; the H.8 release notes list them.

## Source and licence

Board of Governors of the Federal Reserve System, [H.8 Assets and Liabilities of Commercial Banks in the United States](https://www.federalreserve.gov/releases/h8/), from the release's [data package](https://www.federalreserve.gov/releases/h8/data/FRB_h8_xml.zip). A work of the US federal government, in the public domain in the US; this package is also dedicated to the public domain. Please credit the Federal Reserve Board.

## Upkeep

Updated weekly. A GitHub Actions job downloads the H.8 data package every Friday, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The Fed is closing its Data Download Program in 2027, but says the XML file used here will stay on the H.8 release page.
