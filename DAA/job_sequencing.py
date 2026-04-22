class Job:
    def __init__(self, job_id, deadline, profit):
        self.job_id = job_id
        self.deadline = deadline
        self.profit = profit

def schedule_jobs(jobs):
    # 1. Sort jobs based on profit in descending order
    jobs.sort(key=lambda x: x.profit, reverse=True)

    # 2. Find the maximum deadline to decide the number of slots
    max_deadline = max(job.deadline for job in jobs)
    
    # 3. Initialize slots (False means empty) and result array
    slots = [False] * (max_deadline + 1)
    result = [None] * (max_deadline + 1)
    
    total_profit = 0
    job_count = 0

    # 4. Iterate through the sorted jobs
    for job in jobs:
        # Check slots from the deadline back to 1
        for j in range(job.deadline, 0, -1):
            if not slots[j]:
                slots[j] = True
                result[j] = job.job_id
                total_profit += job.profit
                job_count += 1
                break
                
    # Filter out None values from the result
    scheduled_sequence = [job for job in result if job is not None]
    
    return scheduled_sequence, total_profit

# --- Example Usage ---
job_data = [
    Job('J1', 2, 100),
    Job('J2', 1, 19),
    Job('J3', 2, 27),
    Job('J4', 1, 25),
    Job('J5', 3, 15)
]

sequence, profit = schedule_jobs(job_data)

print(f"Optimal Job Sequence: {sequence}")
print(f"Total Profit: {profit}")