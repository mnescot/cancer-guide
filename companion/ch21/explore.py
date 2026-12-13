assert identity(dict(reversed(list(job.items())))) == identity(job)
assert identity(dict(job, transform="r4")) != identity(job)
print("new transform schedules new work")
