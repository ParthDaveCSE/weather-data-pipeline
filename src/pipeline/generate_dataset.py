import pandas as pd
import random
from datetime import datetime, timedelta
import os


def generate_dataset(output_path, num_rows=500):
    """
    Generates a synthetic weather dataset with inconsistent temperature formats.
    """

    data = []
    start_date = datetime(2023, 1, 1)

    for i in range(num_rows):
        temp = random.choice([
            random.uniform(20, 40),
            f"{random.randint(20, 40)}C",
            "missing",
            None
        ])

        date = start_date + timedelta(days=i)

        data.append({
            "date": date.strftime("%Y-%m-%d"),
            "city": random.choice([
                "Delhi", "Mumbai", "Ahmedabad",
                "Lucknow", "Chennai", "Bangalore"
            ]),
            "temperature": temp
        })

    df = pd.DataFrame(data)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"Dataset created at: {output_path}")


if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    output_path = os.path.join(BASE_DIR, "data", "raw", "weather.csv")

    generate_dataset(output_path)