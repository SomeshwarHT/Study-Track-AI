import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def apply_clustering(df):

    features = [
        "study_hours",
        "session_breaks",
        "post_test",
        "attention_span",
        "effectiveness_score"
    ]

    X = df[features]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    kmeans = KMeans(n_clusters=4, random_state=42)
    df["Cluster"] = kmeans.fit_predict(X_scaled)

    cluster_names = {
        0: "Focused Studiers",
        1: "Short Burst Learners",
        2: "Night Owls",
        3: "Distracted Learners"
    }

    df["ClusterName"] = df["Cluster"].map(cluster_names)

    return df, kmeans, scaler