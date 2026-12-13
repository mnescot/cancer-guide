# Rehearse the monitoring plan: which signals move, and how soon?
blocks = (days - 120) // 10                    # ten-morning blocks, 0 to 5
ref_missing = missing[train].mean()           # reference from development
ref_rate = y[train].mean()
n_block = 120                                 # episodes per block
limit_missing = ref_missing + 3 * np.sqrt(
    ref_missing * (1 - ref_missing) / n_block)
limit_rate = ref_rate + 3 * np.sqrt(ref_rate * (1 - ref_rate) / n_block)
print(f"reference: missing {ref_missing:.3f} (limit {limit_missing:.3f}),"
      f" event rate {ref_rate:.3f} (limit {limit_rate:.3f})")
print("block  missing  alert | event rate  alert  labels mature on day")
first_input_alert = first_outcome_alert = None
for block in range(6):
    rows = blocks == block
    miss, rate = missing[rows].mean(), y[rows].mean()
    last_morning = days[rows].max()
    mature_on = last_morning + 9              # 7-day window + 2-day lag
    print(f"{block:5}  {miss:7.3f}  {str(miss > limit_missing):5} |"
          f" {rate:10.3f}  {str(rate > limit_rate):5}  {mature_on}")
    if miss > limit_missing and first_input_alert is None:
        first_input_alert = last_morning      # visible the same morning
    if rate > limit_rate and first_outcome_alert is None:
        first_outcome_alert = mature_on
print("first input alert available on day", first_input_alert)
print("first outcome alert available on day", first_outcome_alert)
assert first_input_alert is not None
assert first_outcome_alert is None or first_outcome_alert > first_input_alert
