import pandas as pd
import re
import matplotlib.pyplot as plt
import seaborn as sns

# Read the CSV file with different encoding
try:
    df = pd.read_csv('Jobs_NYC_Postings - Copy.csv', encoding='utf-8')
except UnicodeDecodeError:
    try:
        df = pd.read_csv('Jobs_NYC_Postings - Copy.csv', encoding='latin1')
    except:
        df = pd.read_csv('Jobs_NYC_Postings - Copy.csv', encoding='cp1252')

# Function to extract hours from text
def extract_hours(text):
    if pd.isna(text) or text.lower() == 'not specified':
        return None
    
    # Common patterns for hours
    patterns = [
        r'(\d+(?:\.\d+)?)\s*hours',  # Matches "35 hours", "17.5 hours"
        r'(\d+(?:\.\d+)?)\s*hrs',    # Matches "35hrs", "17.5hrs"
        r'(\d+(?:\.\d+)?)\s*hours? per week',  # Matches "35 hours per week"
        r'(\d+(?:\.\d+)?)\s*hours? weekly',    # Matches "35 hours weekly"
        r'(\d+)\s*1/2\s*hours?',     # Matches "17 1/2 hours"
        r'(\d+)\s*1/2\s*hrs',        # Matches "17 1/2 hrs"
    ]
    
    # Check for standard 9-5 patterns
    nine_five_patterns = [
        r'9:?00?\s*[aA][mM]\s*[-–]\s*5:?00?\s*[pP][mM]',  # 9:00am - 5:00pm
        r'9\s*[-–]\s*5',  # 9-5
        r'9:?00?\s*[aA][mM]\s*to\s*5:?00?\s*[pP][mM]',  # 9:00am to 5:00pm
        r'9:?00?\s*[aA][mM]\s*until\s*5:?00?\s*[pP][mM]',  # 9:00am until 5:00pm
    ]
    
    # First check for explicit hour numbers
    for pattern in patterns:
        match = re.search(pattern, text.lower())
        if match:
            hours = match.group(1)
            # Handle fractional hours (e.g., "17 1/2")
            if '1/2' in text.lower():
                return float(hours) + 0.5
            return float(hours)
    
    # Then check for 9-5 patterns
    for pattern in nine_five_patterns:
        if re.search(pattern, text.lower()):
            return 40  # Standard 9-5 is 40 hours per week
    
    # If no specific hours found, return None
    return None

# Clean the hour/shift data
df['cleaned_hours'] = df['hour/shift'].apply(extract_hours)

# Create visualizations
plt.figure(figsize=(12, 6))

# Plot 1: Distribution of hours
plt.subplot(1, 2, 1)
hours_counts = df['cleaned_hours'].value_counts().sort_index()
sns.barplot(x=hours_counts.index, y=hours_counts.values)
plt.title('Distribution of Working Hours')
plt.xlabel('Hours per Week')
plt.ylabel('Number of Jobs')

# Plot 2: Pie chart of specified vs unspecified hours
plt.subplot(1, 2, 2)
specified = df['cleaned_hours'].notna().sum()
unspecified = df['cleaned_hours'].isna().sum()
plt.pie([specified, unspecified], labels=['Hours Specified', 'Hours Not Specified'], autopct='%1.1f%%')
plt.title('Proportion of Jobs with Specified Hours')

plt.tight_layout()
plt.savefig('hours_analysis.png')

# Save cleaned data to new CSV
cleaned_df = df[['Job ID', 'hour/shift', 'cleaned_hours']]
cleaned_df.to_csv('cleaned_hours_data.csv', index=False, encoding='utf-8')

# Print summary statistics
print("\nSummary of Hours Data:")
print(f"Total number of jobs: {len(df)}")
print(f"Jobs with specified hours: {specified}")
print(f"Jobs without specified hours: {unspecified}")
print("\nDistribution of specified hours:")
print(hours_counts)

# Print examples of jobs with decimal/fractional hours
print("\nExamples of jobs with decimal/fractional hours:")
decimal_jobs = df[df['hour/shift'].str.contains(r'\d+\s*1/2|\d+\.\d+', case=False, na=False)]
print(decimal_jobs[['Job ID', 'hour/shift', 'cleaned_hours']].head())
