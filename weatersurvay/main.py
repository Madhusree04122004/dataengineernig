from extract import extract_weather_data
from transform import transform_weather_data
from load import load_data
from visualize import visualize_data

def run_pipeline():

    print("Step 1: Extracting Data...")
    df = extract_weather_data()

    print("Step 2: Transforming Data...")
    df = transform_weather_data(df)

    print("Step 3: Loading Data...")
    load_data(df)

    print("Step 4: Visualizing Data...")
    visualize_data(df)

    print("Pipeline Completed Successfully!")

if __name__ == "__main__":
    run_pipeline()