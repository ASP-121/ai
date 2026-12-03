# SET-12 | Q1: Find-S – EnjoySport dataset

# CSV file: enjoysport.csv
# Columns: Sky, AirTemp, Humidity, Wind, Water, Forecast, EnjoySport
import csv
file = open("enjoysport.csv", "r")
rows = csv.DictReader(file)
h = None
attributes = ["Sky", "AirTemp", "Humidity", "Wind", "Water", "Forecast"]
for row in rows:
    if row["EnjoySport"].strip().lower() == "yes":
        sample = [row[name] for name in attributes]
        if h is None:
            h = sample
        else:

            for i in range(len(h)):
                if h[i] != sample[i]:
                    h[i] = "?"
file.close()
print("Most specific hypothesis:", h)
