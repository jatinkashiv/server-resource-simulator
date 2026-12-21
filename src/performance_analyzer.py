
import numpy as np

RESOURCE_NAMES = ["CPU", "RAM", "Disk", "Network"]

def analyze_performance(metrics, num_servers=100, intervals=100):

    metrics = np.asarray(metrics)

    expected_shape = (num_servers * intervals, 4)

    if metrics.shape != expected_shape:
        raise ValueError(
            f"Expected shape {expected_shape}, "
            f"received {metrics.shape}"
        )

    # Convert data into server-wise structure
    server_data = metrics.reshape(num_servers, intervals, 4)

    results = []

    for index, server in enumerate(server_data):

        # Average resource usage
        average_usage = np.mean(server, axis=0)

        # Highest average resource usage
        peak_average = np.max(average_usage)

        # Overall utilization
        overall_average = np.mean(average_usage)

        # Performance score
        score = max(0, 100 - overall_average)

        # Classify server
        if peak_average >= 90:
            status = "Critical"
        elif peak_average >= 70:
            status = "Warning"
        else:
            status = "Healthy"

        results.append({
            "server_id": index + 1,
            "average_usage": average_usage,
            "overall_average": overall_average,
            "performance_score": score,
            "status": status
        })

    return results


def display_performance(results):

    print("\nSERVER PERFORMANCE REPORT")
    print("=" * 75)

    print(
        f"{'Server':<12}"
        f"{'CPU':>10}"
        f"{'RAM':>10}"
        f"{'Disk':>10}"
        f"{'Network':>10}"
        f"{'Score':>10}"
        f"{'Status':>12}"
    )

    print("-" * 75)

    for server in results:

        usage = server["average_usage"]

        print(
            f"{server['server_id']:<12}"
            f"{usage[0]:>10.2f}"
            f"{usage[1]:>10.2f}"
            f"{usage[2]:>10.2f}"
            f"{usage[3]:>10.2f}"
            f"{server['performance_score']:>10.2f}"
            f"{server['status']:>12}"
        )

    # Overall summary
    statuses = [server["status"] for server in results]

    healthy = statuses.count("Healthy")
    warning = statuses.count("Warning")
    critical = statuses.count("Critical")

    print("\nPERFORMANCE SUMMARY")
    print("-" * 40)
    print("Total Servers:", len(results))
    print("Healthy:", healthy)
    print("Warning:", warning)
    print("Critical:", critical)


if __name__ == "__main__":

    from src.data_generator import generate_server_metrics

    data = generate_server_metrics()

    results = analyze_performance(data)

    display_performance(results)
