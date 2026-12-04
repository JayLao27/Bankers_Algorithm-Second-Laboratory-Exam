# Operating Systems Simulation: CPU Scheduling & Banker's Algorithm

## Overview
This Python program simulates two fundamental Operating System concepts:
1. **CPU Scheduling**: Compares Non-Preemptive First-Come, First-Served (FCFS) and Preemptive Round Robin (RR) scheduling using ASCII Gantt charts, Average Waiting Time, and Average Turnaround Time.
2. **Deadlock Avoidance**: Implements Banker's Algorithm to calculate the Need matrix, verify system safety, and generate a Safe Sequence.

## Prerequisites
- Python 3.6 or higher (no external third-party libraries required).

## How to Run
1. Open a terminal or command prompt.
2. Navigate to the directory containing `os_algorithms.py`.
3. Execute the script:
   ```bash
   python os_algorithms.py
   ```
4. Follow the on-screen menu prompts:
   - Enter `1` to run the CPU Scheduling simulation.
   - Enter `2` to run Banker's Algorithm (enter matrix rows as space-separated integers, e.g., `0 1 0`).
   - Enter `3` to exit.
