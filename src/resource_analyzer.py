
import numpy as np


RESOURCE_NAMES = ["CPU", "RAM", "Disk", "Network"]


def analyze_resources(metrics):

    metrics = np.asarray(metrics)

    # Validate input data
    if metrics.ndim != 2 or metrics.shape[1] != 4:
        raise ValueError(
            "Expected a 2D NumPy array with exactly 4 columns."
        )

    analysis = {
        "mean": np.mean(metrics, axis=0),
        "median": np.median(metrics, axis=0),
        "min": np.min(metrics, axis=0),
        "max": np.max(metrics, axis=0),
        "std": np.std(metrics, axis=0),
        "p95": np.percentile(metrics, 95, axis=0)
    }

    return analysis


def display_analysis(analysis):

    print("\nSERVER RESOURCE ANALYSIS")
    print("-" * 75)

    print(
        f"{'Resource':<12}"
        f"{'Mean':>10}"
        f"{'Median':>10}"
        f"{'Min':>10}"
        f"{'Max':>10}"
        f"{'Std':>10}"
        f"{'P95':>10}"
    )

    print("-" * 75)

    for index, resource in enumerate(RESOURCE_NAMES):

        print(
            f"{resource:<12}"
            f"{analysis['mean'][index]:>10.2f}"
            f"{analysis['median'][index]:>10.2f}"
            f"{analysis['min'][index]:>10.2f}"
            f"{analysis['max'][index]:>10.2f}"
            f"{analysis['std'][index]:>10.2f}"
            f"{analysis['p95'][index]:>10.2f}"
        )


if __name__ == "__main__":

    from src.data_generator import generate_server_metrics

    data = generate_server_metrics()

    result = analyze_resources(data)

    display_analysis(result)
