import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text


load_dotenv() 

def get_engine():
    url = os.getenv("DATABASE_URL")
    return create_engine(url)

def save_to_db(df, engine):
    sql = text("""INSERT INTO air_quality (city, time, pm10, pm2_5, nitrogen_dioxide, ozone, us_aqi, fetched_at)
    VALUES (:city, :time, :pm10, :pm2_5, :nitrogen_dioxide, :ozone, :us_aqi, :fetched_at)
    ON CONFLICT (city, time) DO UPDATE SET
    pm10 = EXCLUDED.pm10,
    pm2_5 = EXCLUDED.pm2_5,
    nitrogen_dioxide = EXCLUDED.nitrogen_dioxide,
    ozone = EXCLUDED.ozone,
    us_aqi = EXCLUDED.us_aqi,
    fetched_at = EXCLUDED.fetched_at""")
    
    rows = df.to_dict("records")
    with engine.begin() as conn:
        conn.execute(sql, rows)
        return len(rows)

def main():
    data = fetch_air_quality(28.61, 77.21)
    df = build_dataframe(data, "Delhi")
    engine = get_engine()
    saved_count = save_to_db(df, engine)
    print(f"Saved {saved_count} rows")


if __name__ == "__main__":
    engine = get_engine()
    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM air_quality"))
        print("Rows in air_quality:", result.scalar())

    