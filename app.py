import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from math import pi
from models.clustering import apply_clustering

st.set_page_config(page_title="Study Track AI", layout="wide")

# ---------------------------
# Dummy Login Credentials
# ---------------------------
users = {
    "student1": {"password": "1234", "role": "student"},
    "admin1": {"password": "admin123", "role": "admin"}
}

# ---------------------------
# Session State Setup
# ---------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None

# ---------------------------
# Login Page
# ---------------------------
def login():
    st.title("🔐 Study Track AI Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in users and users[username]["password"] == password:
            st.session_state.logged_in = True
            st.session_state.role = users[username]["role"]
            st.success("Login successful")
            st.rerun()
        else:
            st.error("Invalid credentials")

# ---------------------------
# Logout
# ---------------------------
def logout():
    st.session_state.logged_in = False
    st.session_state.role = None
    st.rerun()

# ---------------------------
# Student Dashboard
# ---------------------------
def student_dashboard(df):
    st.title("🎓 Student Dashboard")

    menu = st.sidebar.selectbox(
        "Select Option",
        ["Study Analysis", "My Progress"]
    )

    if menu == "Study Analysis":
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Study Time vs Post Test")
            fig, ax = plt.subplots()
            sns.scatterplot(x="study_hours", y="post_test", data=df, ax=ax)
            st.pyplot(fig)

        with col2:
            st.subheader("Distraction vs Performance")
            fig, ax = plt.subplots()
            sns.barplot(x="distraction_level", y="post_test", data=df, ax=ax)
            st.pyplot(fig)

    elif menu == "My Progress":
        st.subheader("Study Pattern Distribution")
        fig, ax = plt.subplots()
        df["study_period"].value_counts().plot(
            kind="pie", autopct="%1.1f%%", ax=ax
        )
        ax.set_ylabel("")
        st.pyplot(fig)

# ---------------------------
# Admin Dashboard
# ---------------------------
def admin_dashboard(df):
    st.title("🛠 Admin Dashboard")

    menu = st.sidebar.selectbox(
        "Select Option",
        ["Full Analysis", "Correlation Analysis", "Dataset Overview", "Clustering Dashboard"]
    )

    if menu == "Full Analysis":
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Study Time vs Post Test")
            fig, ax = plt.subplots()
            sns.scatterplot(x="study_hours", y="post_test", data=df, ax=ax)
            st.pyplot(fig)

        with col2:
            st.subheader("Correlation Heatmap")
            fig, ax = plt.subplots(figsize=(6,4))
            sns.heatmap(df.corr(numeric_only=True),
                        annot=True,
                        cmap="coolwarm",
                        ax=ax)
            st.pyplot(fig)

    elif menu == "Correlation Analysis":
        st.subheader("Correlation Heatmap")
        fig, ax = plt.subplots(figsize=(8,5))
        sns.heatmap(df.corr(numeric_only=True),
                    annot=True,
                    cmap="coolwarm",
                    ax=ax)
        st.pyplot(fig)

    elif menu == "Dataset Overview":
        st.write(df.head())
        st.metric("Total Students", len(df))
        st.metric("Avg Study Hours", round(df["study_hours"].mean(), 2))
        st.metric("Avg Effectiveness", round(df["effectiveness_score"].mean(), 2))

    elif menu == "Clustering Dashboard":

        st.subheader("Student Behavior Clustering")

        df, kmeans, scaler = apply_clustering(df)
        
        # -------------------------
        # Scatter Plot
        # -------------------------
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Cluster Visualization")
            fig, ax = plt.subplots()
            sns.scatterplot(
                data=df,
                x="study_hours",
                y="distraction_level",
                hue="ClusterName",
                palette="Set2",
                ax=ax
            )
            st.pyplot(fig)

        # -------------------------
        # Cluster Distribution
        # -------------------------
        with col2:
            st.subheader("Cluster Distribution (%)")
            cluster_counts = df["ClusterName"].value_counts(normalize=True) * 100
            st.write(cluster_counts)

        # -------------------------
        # Radar Chart
        # -------------------------
        st.subheader("Cluster Profile Radar Chart")

        selected_cluster = st.selectbox(
            "Select Cluster",
            df["ClusterName"].unique()
        )

        metrics = [
            "study_hours",
            "session_breaks",
            "post_test",
            "attention_span"
        ]

        values = (
            df[df["ClusterName"] == selected_cluster]
            [metrics]
            .mean()
            .tolist()
        )

        N = len(metrics)
        angles = [n / float(N) * 2 * pi for n in range(N)]

        values += values[:1]
        angles += angles[:1]

        fig = plt.figure()
        ax = plt.subplot(111, polar=True)

        plt.xticks(angles[:-1], metrics)
        ax.plot(angles, values)
        ax.fill(angles, values, alpha=0.25)

        st.pyplot(fig)

# ---------------------------
# Main App
# ---------------------------
if not st.session_state.logged_in:
    login()
else:
    df = pd.read_csv("data/student_study_dataset.csv")

    st.sidebar.button("Logout", on_click=logout)

    if st.session_state.role == "student":
        student_dashboard(df)
    elif st.session_state.role == "admin":
        admin_dashboard(df)
