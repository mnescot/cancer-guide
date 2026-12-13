# Who moved? Compare the migrating patients with their old and new groups.
old_stage = assign_stage(burden, detectable=4.0)
new_stage = assign_stage(burden, detectable=3.0)
moved = (old_stage == "regional") & (new_stage == "metastatic")
stayed_regional = (old_stage == "regional") & ~moved
always_metastatic = old_stage == "metastatic"
for label, group in [("stayed regional", stayed_regional),
                     ("moved to metastatic", moved),
                     ("always metastatic", always_metastatic)]:
    print(f"{label:20} n={group.sum():5}  "
          f"five-year survival {100 * alive[group].mean():.1f}%")
# The movers do worse than the group they left, better than the one they join.
assert alive[stayed_regional].mean() > alive[moved].mean()
assert alive[moved].mean() > alive[always_metastatic].mean()

# A comparison that is immune to relabeling: fix the groups by true burden.
bands = np.digitize(burden, [1.5, 3.0, 4.0])
print("survival within fixed burden bands:",
      [float(round(100 * alive[bands == b].mean(), 1)) for b in range(4)])
