import matplotlib.pyplot as plt

def visualize_data(df):

    plt.figure(figsize=(6,4))

    plt.bar(df["city"], df["temperature"])

    plt.title("Weather Data")
    plt.xlabel("City")
    plt.ylabel("Temperature (Celsius)")

    plt.show()