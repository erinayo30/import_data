from pathlib import Path
import csv

import matplotlib.pyplot as plt

path = Path('weather_data/sitka_weather_07-2021_simple.csv')
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)

for index, column_header in enumerate(header_row):
    print(index, column_header)

# Extract High Temperatures
highs = []
for row in reader:
    high = int(row[4])
    highs.append(high)


# plot the graph for High tempratures
plt.style.use('seaborn-v0_8')
fig, ax =plt.subplots()
ax.plot(highs, color='red')
# format plot
ax.set_title("Daily high temperature, July 2021", fontsize=24)
ax.set_xlabel("", fontsize=16)
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=14)

plt.show()

print(highs)