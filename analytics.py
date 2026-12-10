"""Pandas-based productivity summaries and Matplotlib charts."""
import os
import pandas as pd
import matplotlib.pyplot as plt

class ProductivityAnalytics:
    def __init__(self, file_path="tasks.csv", chart_dir="charts"):
        self.file_path = file_path
        self.chart_dir = chart_dir
        os.makedirs(self.chart_dir, exist_ok=True)

    def load_data(self):
        try:
            data = pd.read_csv(self.file_path)
        except FileNotFoundError:
            raise FileNotFoundError("Task data file was not found.")
        if data.empty:
            return data
        for column in ("status", "category", "priority"):
            if column not in data.columns:
                raise ValueError(f"Required column missing: {column}")
        return data

    def show_summary(self):
        data = self.load_data()
        if data.empty:
            print("No task records available for analysis.")
            return
        total = len(data)
        completed = int((data["status"] == "Completed").sum())
        pending = total - completed
        rate = (completed / total) * 100 if total else 0
        print("\n--- PRODUCTIVITY SUMMARY ---")
        print(f"Total tasks: {total}")
        print(f"Completed tasks: {completed}")
        print(f"Pending tasks: {pending}")
        print(f"Completion rate: {rate:.1f}%")
        print("\nTasks by category:")
        print(data.groupby("category").size().to_string())
        print("\nTasks by priority:")
        print(data.groupby("priority").size().to_string())

    def generate_charts(self):
        data = self.load_data()
        if data.empty:
            print("No task records available. Add tasks before generating charts.")
            return []
        status_counts = data["status"].value_counts().reindex(
            ["Completed", "Pending"], fill_value=0)
        plt.figure(figsize=(6, 4))
        plt.pie(status_counts.values, labels=status_counts.index,
                autopct="%1.1f%%", startangle=90)
        plt.title("Task Completion Status")
        plt.tight_layout()
        status_path = os.path.join(self.chart_dir, "completion_chart.png")
        plt.savefig(status_path, dpi=150)
        plt.close()

        category_counts = data.groupby("category").size().sort_values(ascending=False)
        plt.figure(figsize=(7, 4))
        category_counts.plot(kind="bar")
        plt.title("Tasks by Category")
        plt.xlabel("Category")
        plt.ylabel("Number of Tasks")
        plt.xticks(rotation=25, ha="right")
        plt.tight_layout()
        category_path = os.path.join(self.chart_dir, "category_chart.png")
        plt.savefig(category_path, dpi=150)
        plt.close()

        if "completed_at" in data.columns:
            completed = data[data["status"] == "Completed"].copy()
            if not completed.empty:
                completed["completed_at"] = pd.to_datetime(completed["completed_at"], errors="coerce")
                trend = completed.dropna(subset=["completed_at"]).groupby(
                    completed["completed_at"].dt.date).size()
                if not trend.empty:
                    plt.figure(figsize=(7, 4))
                    trend.plot(kind="line", marker="o")
                    plt.title("Completed Tasks Over Time")
                    plt.xlabel("Completion Date")
                    plt.ylabel("Tasks Completed")
                    plt.tight_layout()
                    plt.savefig(os.path.join(self.chart_dir, "completion_trend.png"), dpi=150)
                    plt.close()
        print("Charts generated in the 'charts' folder:")
        print(f"- {status_path}")
        print(f"- {category_path}")
        return [status_path, category_path]
