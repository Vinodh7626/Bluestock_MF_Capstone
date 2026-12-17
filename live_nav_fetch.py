import requests
import pandas as pd

scheme_codes = [125497, 119551, 120503, 118632, 119092, 120841]

for scheme_code in scheme_codes:
    url = f"https://api.mfapi.in/mf/{scheme_code}"
    response = requests.get(url)
    data = response.json()

    scheme_name = data["meta"]["scheme_name"]
    df = pd.DataFrame(data["data"])
    df["scheme_code"] = scheme_code
    df["scheme_name"] = scheme_name

    print(f"\n{scheme_code} - {scheme_name}")
    print(df.head())

    df.to_csv(f"data/raw/live_nav_{scheme_code}.csv", index=False)
    print(f"Saved: data/raw/live_nav_{scheme_code}.csv")

print("\nLive NAV fetch complete!")