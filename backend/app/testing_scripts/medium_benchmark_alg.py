import sys
import os
import random
import time
import tracemalloc
import matplotlib.pyplot as plt

# Add parent directory to path to access app modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy.orm import Session
from database import SessionLocal
from app.scripts.assign_students import run_ifs_assignment, filter_students_by_ids
from sqlalchemy import text

N_RUNS = 10
STUDENT_LIMIT = 50

results = {
    'run': [],
    'time_sec': [],
    'memory_mb': [],
    'assigned': [],
    'unassigned': []
}

def get_random_students(db: Session, limit: int):
    student_ids = [row[0] for row in db.execute(
        text('SELECT user_id FROM "user" WHERE role = :role'),
        {"role": "student"}
    ).fetchall()]
    return random.sample(student_ids, limit)

def benchmark_run(run_index: int):
    db = SessionLocal()
    selected_ids = get_random_students(db, STUDENT_LIMIT)
    filter_students_by_ids(selected_ids)

    tracemalloc.start()
    start_time = time.perf_counter()
    result = run_ifs_assignment(db, benchmarking_mode=True)
    end_time = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    results['run'].append(run_index)
    results['time_sec'].append(round(end_time - start_time, 3))
    results['memory_mb'].append(round(peak / 1024 / 1024, 2))
    results['assigned'].append(result["assigned_users"])
    results['unassigned'].append(len(result["unassigned"]))

if __name__ == "__main__":
    for i in range(1, N_RUNS + 1):
        print(f"🔁 Run {i}")
        benchmark_run(i)

    print(results)
    # Plotting
    plt.figure(figsize=(15, 4))

    # Time
    plt.subplot(1, 3, 1)
    plt.plot(results['run'], results['time_sec'], marker='o')
    plt.title('Execution Time per Run (50 Students)')
    plt.xlabel('Run')
    plt.ylabel('Time (s)')

    # Memory
    plt.subplot(1, 3, 2)
    plt.plot(results['run'], results['memory_mb'], marker='o', color='green')
    plt.title('Memory Usage per Run')
    plt.xlabel('Run')
    plt.ylabel('Peak Memory (MB)')

    # Accuracy
    plt.subplot(1, 3, 3)
    plt.plot(results['run'], results['assigned'], label='Assigned', marker='o', color='orange')
    plt.plot(results['run'], results['unassigned'], label='Unassigned', marker='o', color='red')
    plt.title('Assignment Results per Run')
    plt.xlabel('Run')
    plt.ylabel('Number of Students')
    plt.legend()

    plt.tight_layout()
    plt.savefig("pictures/benchmark_medium_results.png")
    print("✅ Saved chart to benchmark_medium_results.png")
