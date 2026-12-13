# Replay one week: count capture on the full roster and split two lists.
roster = [f"P{i:02}" for i in range(1, 13)]          # frozen at 08:00
unscored = {"P11", "P12"}                            # feed arrived late
scores = {p: s for p, s in zip(roster[:10], [.62, .55, .51, .40, .33,
                                             .30, .22, .18, .12, .08])}
staff_list = ["P01", "P04", "P06"]                   # what the nurses chose
events = {"P01", "P02", "P05", "P11", "P12"}         # recorded by day 7

model_list = sorted(scores, key=scores.get, reverse=True)[:3]
captured = len(events & set(model_list))
among_scored = captured / len(events - unscored)
on_roster = captured / len(events)
print("model list:", model_list)
print(f"capture among scored {among_scored:.2f}, on roster {on_roster:.2f}")
assert (round(among_scored, 2), on_roster) == (0.67, 0.4)

# Partition the roster by which list selected each person.
groups = {"both": [], "model only": [], "staff only": [], "neither": []}
for person in roster:
    in_model, in_staff = person in model_list, person in staff_list
    key = ("both" if in_model and in_staff else "model only" if in_model
           else "staff only" if in_staff else "neither")
    groups[key].append(person)
for name, members in groups.items():
    hits = len(events & set(members))
    print(f"{name:10} n={len(members):2}  events={hits}")
difference = (len(events & set(groups["model only"]))
              - len(events & set(groups["staff only"])))
print("difference in captured events (model - staff):", difference)
assert difference == captured - len(events & set(staff_list))
