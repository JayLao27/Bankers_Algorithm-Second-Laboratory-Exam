from collections import deque

# ==========================================
# PART 1: CPU SCHEDULING ALGORITHMS
# ==========================================

def print_gantt_chart(gantt_blocks):
    """
    Prints a formatted ASCII Gantt Chart from a list of (process_id, start_time, end_time).
    """
    print("\n--- Gantt Chart ---")
    top_bar = " "
    mid_bar = "|"
    time_bar = f"{gantt_blocks[0][1]}"

    for pid, start, end in gantt_blocks:
        label = f" {pid} "
        width = max(len(label), 5)
        top_bar += "-" * width + " "
        mid_bar += label.center(width) + "|"
        time_bar += str(end).rjust(width + 1)

    print(top_bar)
    print(mid_bar)
    print(top_bar)
    print(time_bar)


def fcfs_scheduling(processes):
    """
    Non-Preemptive First Come First Serve (FCFS) Scheduling.
    processes: list of dicts with 'pid', 'arrival', 'burst'
    """
    # Sort processes by Arrival Time (and PID as tie-breaker)
    procs = sorted(processes, key=lambda x: (x['arrival'], x['pid']))
    current_time = 0
    gantt_blocks = []
    total_wt = 0
    total_tat = 0

    print("\n==========================================")
    print("  NON-PREEMPTIVE: FCFS SCHEDULING")
    print("==========================================")
    print(f"{'PID':<8}{'Arrival':<10}{'Burst':<8}{'Finish':<10}{'Turnaround':<12}{'Waiting':<10}")

    for p in procs:
        # If CPU is idle before process arrives, jump to arrival time
        if current_time < p['arrival']:
            gantt_blocks.append(("IDLE", current_time, p['arrival']))
            current_time = p['arrival']

        start_time = current_time
        finish_time = start_time + p['burst']
        tat = finish_time - p['arrival']   # Turnaround Time = Finish - Arrival
        wt = tat - p['burst']              # Waiting Time = Turnaround - Burst

        total_tat += tat
        total_wt += wt
        gantt_blocks.append((p['pid'], start_time, finish_time))
        current_time = finish_time

        print(f"{p['pid']:<8}{p['arrival']:<10}{p['burst']:<8}{finish_time:<10}{tat:<12}{wt:<10}")

    n = len(procs)
    print_gantt_chart(gantt_blocks)
    print(f"\nAverage Turnaround Time: {total_tat / n:.2f}")
    print(f"Average Waiting Time:    {total_wt / n:.2f}")


def round_robin_scheduling(processes, quantum):
    """
    Preemptive Round Robin (RR) Scheduling.
    processes: list of dicts with 'pid', 'arrival', 'burst'
    quantum: integer time slice
    """
    procs = sorted(processes, key=lambda x: (x['arrival'], x['pid']))
    n = len(procs)
    remaining_burst = {p['pid']: p['burst'] for p in procs}
    finish_time = {}
    
    current_time = 0
    completed = 0
    idx = 0
    ready_queue = deque()
    gantt_blocks = []

    # Enqueue processes that arrive at time 0
    while idx < n and procs[idx]['arrival'] <= current_time:
        ready_queue.append(procs[idx])
        idx += 1

    while completed < n:
        if not ready_queue:
            # CPU is idle until the next process arrives
            next_arrival = procs[idx]['arrival']
            gantt_blocks.append(("IDLE", current_time, next_arrival))
            current_time = next_arrival
            while idx < n and procs[idx]['arrival'] <= current_time:
                ready_queue.append(procs[idx])
                idx += 1

        current_proc = ready_queue.popleft()
        pid = current_proc['pid']

        # Execute for either the time quantum or remaining burst time
        exec_time = min(quantum, remaining_burst[pid])
        start_time = current_time
        current_time += exec_time
        remaining_burst[pid] -= exec_time
        gantt_blocks.append((pid, start_time, current_time))

        # Check for new arrivals during this time slice BEFORE re-queuing current process
        while idx < n and procs[idx]['arrival'] <= current_time:
            ready_queue.append(procs[idx])
            idx += 1

        if remaining_burst[pid] > 0:
            ready_queue.append(current_proc)
        else:
            completed += 1
            finish_time[pid] = current_time

    print("\n==========================================")
    print(f"  PREEMPTIVE: ROUND ROBIN (Quantum = {quantum})")
    print("==========================================")
    print(f"{'PID':<8}{'Arrival':<10}{'Burst':<8}{'Finish':<10}{'Turnaround':<12}{'Waiting':<10}")

    total_tat = 0
    total_wt = 0
    for p in procs:
        pid = p['pid']
        ft = finish_time[pid]
        tat = ft - p['arrival']
        wt = tat - p['burst']
        total_tat += tat
        total_wt += wt
        print(f"{pid:<8}{p['arrival']:<10}{p['burst']:<8}{ft:<10}{tat:<12}{wt:<10}")

    print_gantt_chart(gantt_blocks)
    print(f"\nAverage Turnaround Time: {total_tat / n:.2f}")
    print(f"Average Waiting Time:    {total_wt / n:.2f}")


def run_cpu_scheduling():
    print("\n--- CPU Scheduling Input ---")
    n = int(input("Enter number of processes: "))
    processes = []

    for i in range(n):
        pid = f"P{i+1}"
        arrival = int(input(f"Enter Arrival Time for {pid}: "))
        burst = int(input(f"Enter Burst Time for {pid}: "))
        processes.append({'pid': pid, 'arrival': arrival, 'burst': burst})

    quantum = int(input("Enter Time Quantum (for Round Robin): "))

    fcfs_scheduling(processes)
    round_robin_scheduling(processes, quantum)


# ==========================================
# PART 2: BANKER'S ALGORITHM
# ==========================================

def run_bankers_algorithm():
    print("\n--- Banker's Algorithm Input ---")
    n = int(input("Enter number of processes: "))
    m = int(input("Enter number of resource types: "))

    print("\nEnter Allocation Matrix (space-separated values per row):")
    allocation = []
    for i in range(n):
        row = list(map(int, input(f"Process P{i}: ").split()))
        allocation.append(row)

    print("\nEnter Maximum Matrix (space-separated values per row):")
    maximum = []
    for i in range(n):
        row = list(map(int, input(f"Process P{i}: ").split()))
        maximum.append(row)

    available = list(map(int, input("\nEnter Available Resources (space-separated): ").split()))

    # Calculate Need Matrix: Need[i][j] = Max[i][j] - Allocation[i][j]
    need = [[maximum[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]

    finish = [False] * n
    safe_sequence = []
    work = available[:]  # Copy available resources to work vector

    # Safety Algorithm Loop
    while len(safe_sequence) < n:
        found_process = False
        for i in range(n):
            if not finish[i]:
                # Check if Need[i] <= Work for all resources
                if all(need[i][j] <= work[j] for j in range(m)):
                    # Simulate process execution and release of allocated resources
                    for j in range(m):
                        work[j] += allocation[i][j]
                    safe_sequence.append(f"P{i}")
                    finish[i] = True
                    found_process = True

        # If no process could be satisfied in a full pass, system is unsafe
        if not found_process:
            break

    print("\n==========================================")
    print("  BANKER'S ALGORITHM RESULT")
    print("==========================================")
    if len(safe_sequence) == n:
        print("System State: SAFE STATE")
        print("Safe Sequence:", " -> ".join(safe_sequence))
    else:
        print("System State: UNSAFE STATE (Deadlock may occur; no safe sequence exists)")


# ==========================================
# MAIN MENU
# ==========================================

def main():
    while True: 
        print("\n==========================================")
        print("  OS CONCEPTS SIMULATOR")
        print("==========================================")
        print("1. CPU Scheduling (FCFS & Round Robin)")
        print("2. Banker's Algorithm (Deadlock Avoidance)")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == '1':
            run_cpu_scheduling()
        elif choice == '2':
            run_bankers_algorithm()
        elif choice == '3':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
