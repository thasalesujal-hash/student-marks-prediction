"""
Student Performance Dataset Generator
Generates a synthetic dataset of 1000 students with realistic correlations.
"""

import pandas as pd
import numpy as np
import os

def generate_dataset(num_students=1000, output_path="student_data.csv"):
    """Generate a synthetic student performance dataset."""
    np.random.seed(42)

    # Generate features
    hours_studied = np.round(np.random.uniform(1, 9, num_students), 1)
    attendance = np.round(np.random.uniform(40, 100, num_students), 1)
    previous_scores = np.round(np.random.uniform(30, 100, num_students), 1)
    sleep_hours = np.round(np.random.uniform(4, 9, num_students), 1)
    practice_papers = np.random.randint(0, 11, num_students)

    # Calculate performance index with weighted formula + noise
    performance = (
        hours_studied * 2.8 +
        attendance * 0.3 +
        previous_scores * 0.35 +
        sleep_hours * 1.2 +
        practice_papers * 1.5 +
        np.random.normal(0, 3, num_students)  # noise
    )

    # Clip to 0-100 range
    performance = np.clip(np.round(performance, 1), 0, 100)

    # Create DataFrame
    df = pd.DataFrame({
        "Hours_Studied": hours_studied,
        "Attendance": attendance,
        "Previous_Scores": previous_scores,
        "Sleep_Hours": sleep_hours,
        "Practice_Papers": practice_papers,
        "Performance_Index": performance
    })

    # Save to CSV
    script_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(script_dir, output_path)
    df.to_csv(filepath, index=False)
    print("[OK] Dataset generated successfully!")
    print(f"   Saved to: {filepath}")
    print(f"   Total records: {len(df)}")
    print(f"   Performance Index range: {df['Performance_Index'].min()} - {df['Performance_Index'].max()}")
    print(f"   Performance Index mean: {df['Performance_Index'].mean():.2f}")
    print(f"\n   Feature Summary:")
    print(df.describe().round(2).to_string())
    return df

if __name__ == "__main__":
    generate_dataset()
