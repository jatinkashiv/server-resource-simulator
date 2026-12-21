
import numpy as np

RESOURCE_NAMES = ["CPU", "RAM", "Disk", "Network"]

THRESHOLDS = np.array([80, 85, 90, 90])

BOTTLENECK_PERCENTAGE = 10

def detect_bottlenecks(
    metrics,
    num_servers=100,
    intervals=100
):
    metrics = np.asarray(metrics)

    expected_records = num_servers * intervals

    if metrics.shape != (expected_records, 4):
        raise ValueError(
            f"Expected shape ({expected_records}, 4), "
            f"but received {metrics.shape}"
        )

    # Reshape data into:
    # (number of servers, intervals, resources)
    server_data = metrics.reshape(
        num_servers,
        intervals,
        4
    )

    results = []

    for server_index in range(num_servers):

        current_server = server_data[server_index]

        # Percentage of intervals above each threshold
        high_usage = np.mean(
            current_server > THRESHOLDS,
            axis=0
        ) * 100

        # Maximum usage for each resource
        max_usage = np.max(current_server, axis=0)

        # Average usage for each resource
        avg_usage = np.mean(current_server, axis=0)

        bottlenecks = []

        for resource_index, resource in enumerate(RESOURCE_NAMES):

            if high_usage[resource_index] >= BOTTLENECK_PERCENTAGE:
                bottlenecks.append(resource)

        results.append({
            "server_id": server_index + 1,
            "average_usage": avg_usage,
            "maximum_usage": max_usage,
            "high_usage_percentage": high_usage,
            "bottlenecks": bottlenecks
        })

    return results


def display_bottlenecks(results):

    print("\nSERVER BOTTLENECK REPORT")
    print("=" * 75)

    detected_count = 0

    for server in results:

        if server["bottlenecks"]:

            detected_count += 1

            print(f"\nServer ID: {server['server_id']}")
            print("Bottlenecks:", ", ".join(server["bottlenecks"]))

            for index, resource in enumerate(RESOURCE_NAMES):

                print(
                    f"{resource:<10}"
                    f"Average: {server['average_usage'][index]:6.2f}% | "
                    f"Maximum: {server['maximum_usage'][index]:6.2f}% | "
                    f"High usage: "
                    f"{server['high_usage_percentage'][index]:6.2f}%"
                )

    print("\n" + "=" * 75)
    print(f"Servers analyzed: {len(results)}")
    print(f"Servers with bottlenecks: {detected_count}")


if __name__ == "__main__":

    from src.data_generator import generate_server_metrics

    data = generate_server_metrics()

    results = detect_bottlenecks(data)

    display_bottlenecks(results)
