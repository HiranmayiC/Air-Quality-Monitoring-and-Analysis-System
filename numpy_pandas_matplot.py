import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def analyze(data):
    if not data:
        print("No data available!")
        return

    df = pd.DataFrame(data)

    print("\n--- STATISTICS ---")
    print("Average PM2.5:", np.mean(df["pm25"]))
    print("Average PM10:", np.mean(df["pm10"]))
    print("Average CO2:", np.mean(df["co2"]))

    print("\n--- LOCATION COUNT ---")
    print(df["location"].value_counts())


def visualize(data):
    if not data:
        print("No data available!")
        return

    df = pd.DataFrame(data)

    df.plot(x="location", y=["pm25", "pm10", "co2"], kind="bar")
    plt.title("Pollution Levels by Location")
    plt.show()