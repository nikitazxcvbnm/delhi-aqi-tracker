from db import get_engine, save_to_db
import requests
import pandas as pd
BASE_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

def fetch_air_quality(lat, lon):
    params = {
        "latitude" : lat,
        "longitude" : lon,
        "hourly" : 'pm10,pm2_5,nitrogen_dioxide,ozone,us_aqi',
        "timezone" : "Asia/Kolkata"
    }
    response = requests.get(BASE_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    if "hourly" not in data:
        raise ValueError("API response has no hourly data")
    return data

def build_dataframe(data, city):
    df = pd.DataFrame(data['hourly'])
    df['time'] = pd.to_datetime(df['time'])
    df['city'] = city
    df['fetched_at'] = pd.Timestamp.now()
    return df

def main():
    data = fetch_air_quality(28.61, 77.21)
    df = build_dataframe(data, "Delhi")
    print(df.head())
    print(df.shape)

    engine = get_engine()
    saved_count = save_to_db(df, engine)
    print(f"Saved {saved_count} rows")


if __name__ == "__main__":
    main()

    # print(response.url)

    # print(data['hourly'])
# print(len(data['hourly']['time']))
# print(data.keys())


# print(df)
# print(df.head())
# print(df.shape)
# print(df.columns)
# print(df.dtypes)
