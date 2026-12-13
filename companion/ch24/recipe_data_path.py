# Sizing arithmetic for getting a cohort to a job (illustrative numbers).
GIB, MIB = 1024**3, 1024**2

cohort = 24 * GIB
rate = 80 * MIB                                  # sequential bytes/second
print(f"download once: {cohort / rate:.0f} s before overhead")
assert round(cohort / rate) == 307

read_fraction = 0.08                             # job touches 8% of files
print(f"ideal on-demand read: {read_fraction * cohort / GIB:.2f} GiB")
for rereads in (1, 5, 13):                       # each file fetched n times
    moved = read_fraction * rereads * cohort / GIB
    verdict = "more" if moved > 24 else "less"
    print(f"  {rereads:2} remote reads per file: {moved:5.2f} GiB "
          f"({verdict} than one full download)")

# Peak disk: everything that coexists, with 20% of the disk kept free.
peak = 24 + 18 + 6 + 4                           # GiB
capacity = peak / 0.8
print(f"peak {peak} GiB needs a disk of at least {capacity:.0f} GiB")
print(f"adding 20% to the peak gives only {peak * 1.2:.1f} GiB")
assert capacity == 65 and round(peak * 1.2, 1) == 62.4
assert (65 - peak) / 65 == 0.2 and (62.4 - peak) / 62.4 < 0.2
