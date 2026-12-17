import numpy as np

def generate_server_metrics(num_servers= 100, intervals = 100):

    total_records = num_servers * intervals

    #generate CPU utilization
    cpu = np.random.normal(55, 15, total_records)

    #Generate RAM utilization
    ram = np.random.normal(65, 12, total_records)

    #Generate Disk utilization
    disk = np.random.normal(45, 10, total_records)

    #Generate Network utilization
    network = np.random.normal(40, 18, total_records)

    # Restrict values between 0 and 100
    cpu = np.clip(cpu, 0, 100)
    ram = np.clip(ram, 0, 100)
    disk = np.clip(disk, 0, 100)
    network = np.clip(network, 0, 100)

    #Combine all resource metrics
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