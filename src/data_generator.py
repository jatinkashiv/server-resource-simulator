
import numpy as np

def generate_server_metrics(num_servers=100, intervals=100, seed=42):
    rng = np.random.default_rng(seed)

    total_records = num_servers * intervals

    # Generate time-based workload patterns
    time = np.linspace(0, 4 * np.pi, intervals)

    cpu_base = 55 + 15 * np.sin(time)
    ram_base = 60 + 8 * np.sin(time / 2)
    disk_base = 45 + 5 * np.sin(time / 3)
    network_base = 40 + 20 * np.sin(time)

    # Repeat patterns for each server
    cpu = np.tile(cpu_base, num_servers)
    ram = np.tile(ram_base, num_servers)
    disk = np.tile(disk_base, num_servers)
    network = np.tile(network_base, num_servers)

    # Add random variations
    cpu += rng.normal(0, 10, total_records)
    ram += rng.normal(0, 8, total_records)
    disk += rng.normal(0, 5, total_records)
    network += rng.normal(0, 12, total_records)

    # Introduce occasional workload spikes
    spike_count = int(total_records * 0.02)
    spike_indices = rng.choice(
        total_records, spike_count, replace=False
    )

    cpu[spike_indices] += rng.uniform(20, 40, spike_count)
    network[spike_indices] += rng.uniform(20, 50, spike_count)

    # Keep metrics within valid limits
    cpu = np.clip(cpu, 0, 100)
    ram = np.clip(ram, 0, 100)
    disk = np.clip(disk, 0, 100)
    network = np.clip(network, 0, 100)

    metrics = np.column_stack((cpu, ram, disk, network))

    return metrics


if __name__ == "__main__":
    data = generate_server_metrics()

    print("Server Metrics Shape:", data.shape)
    print("\nFirst 5 Records:\n", data[:5])

    print("\nMinimum Usage:", data.min(axis=0))
    print("Maximum Usage:", data.max(axis=0))
    print("Average Usage:", data.mean(axis=0))
    print("Standard Deviation:", data.std(axis=0))
