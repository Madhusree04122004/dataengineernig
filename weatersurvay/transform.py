def transform_weather_data(df):

    # Convert Kelvin to Celsius
    df["temperature"] = df["temperature"] - 273.15

    # Round value
    df["temperature"] = df["temperature"].round(2)

    return df