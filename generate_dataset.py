import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

data = {
    "student_id": range(1, n+1),
    "study_hours": np.round(np.random.uniform(1, 6, n), 2),
    "attention_span": np.random.randint(30, 90, n),
    "session_breaks": np.random.randint(1, 6, n),
    "learning_method": np.random.choice(
        ["Visual", "Auditory", "Kinesthetic", "Reading/Writing"], n),
    "subject": np.random.choice(
        ["Maths", "Physics", "Biology", "Computer", "Chemistry"], n),
    "study_period": np.random.choice(
        ["Morning", "Afternoon", "Evening", "Night"], n),
    "motivation_level": np.random.randint(1, 6, n),
    "distraction_level": np.random.choice(
        ["Low", "Medium", "High"], n),
}

df = pd.DataFrame(data)

# Pre-test score
df["pre_test"] = np.random.randint(40, 75, n)

# Make post_test dependent on study_hours + attention
df["post_test"] = (
    df["pre_test"] +
    (df["study_hours"] * 5) +
    (df["attention_span"] * 0.1) -
    (df["session_breaks"] * 2)
).astype(int)

# Effectiveness
df["effectiveness_score"] = df["post_test"] - df["pre_test"]

df.to_csv("student_study_dataset.csv", index=False)

print("Dataset Generated Successfully!")
