from calendar import firstweekday
from pathlib import Path
import csv

import matplotlib.pyplot as plt
from datetime import datetime


path = Path('weather_data/sitka_weather_07-2021_simple.csv')
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)

# Extract dates and high temperature
dates, highs, lows = [], [], []

for index, column_header in enumerate(header_row):
    print(index, column_header)

# Extract High Temperatures

for row in reader:
    current_date = datetime.strptime(row[2] , '%Y-%m-%d')
    high = int(row[4])
    dates.append(current_date)
    highs.append(high)
    low =int(row[5])
    lows.append(low)


# plot the graph for High tempratures
plt.style.use('seaborn-v0_8')
fig, ax =plt.subplots()
ax.plot(dates, highs, color='red', alpha=0.5)
ax.plot(dates, lows, color='blue', alpha=0.5)
ax.fill_between(dates, highs, lows, color='green', alpha=0.5)

# format plot
ax.set_xlabel("", fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=14)
ax.set_title("Daily high temperature, July 2021", fontsize=24)
ax.set_title("Daily low temperature, 2021", fontsize=24)

first_date = datetime.strptime('2021-07-01', '%Y-%m-%d')
plt.show()

print(first_date)
print(highs)
print(lows)