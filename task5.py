import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the traffic accident dataset
df = pd.read_csv("US_Accidents_March23.csv")

# Display basic information
print(df.head())
print(df.info())
print(df.describe())
# Check missing values
print(df.isnull().sum())
# Analyze accident severity
print(df['Severity'].value_counts())
# Convert start time to datetime
df['Start_Time'] = pd.to_datetime(df['Start_Time'], format='mixed', errors='coerce')

# Extract hour
df['Hour'] = df['Start_Time'].dt.hour

# Count accidents by hour
print(df['Hour'].value_counts().sort_index())
# Extract day of the week
df['Day'] = df['Start_Time'].dt.day_name()

# Count accidents by day
print(df['Day'].value_counts())
# Analyze accidents by weather condition
print(df['Weather_Condition'].value_counts().head(10))
from pathlib import Path

output_folder = Path(__file__).resolve().parent

# Analyze accidents by state
print("\nAccidents by State:")
print(df['State'].value_counts().head(10))

# Graph 1: Accidents by hour
plt.figure(figsize=(10, 5))
df['Hour'].value_counts().sort_index().plot(kind='bar')
plt.title('Traffic Accidents by Hour')
plt.xlabel('Hour of Day')
plt.ylabel('Number of Accidents')
plt.tight_layout()
plt.savefig(output_folder / 'accidents_by_hour.png')
plt.show()

# Graph 2: Accidents by severity
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='Severity')
plt.title('Accidents by Severity')
plt.xlabel('Severity')
plt.ylabel('Number of Accidents')
plt.tight_layout()
plt.savefig(output_folder / 'accidents_by_severity.png')
plt.show()

# Graph 3: Accidents by day
plt.figure(figsize=(10, 5))
day_order = ['Monday', 'Tuesday', 'Wednesday',
             'Thursday', 'Friday', 'Saturday', 'Sunday']

df['Day'].value_counts().reindex(day_order).plot(kind='bar')
plt.title('Traffic Accidents by Day')
plt.xlabel('Day')
plt.ylabel('Number of Accidents')
plt.tight_layout()
plt.savefig(output_folder / 'accidents_by_day.png')
plt.show()

print("\nTask 05 Traffic Accident Analysis Completed Successfully!")