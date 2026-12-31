"""
1.
<p>Create the raw member data of a fictional gym in 'gym_numpy_case.ipynb' after `np.random.seed(11)`: `member_id` from 1 to 150,
`age` with `np.random.randint(18, 61, 150)`, `plan_months` with `np.random.choice([1, 3, 6, 12], size=150, p=[0.4, 0.3, 0.2, 0.1])
`, `monthly_fee` as floats chosen from 800, 1200 and 1500, and `visits` with `np.random.randint(0, 31, 150)`. Then damage the data
by setting 8 random visits to -1 and 5 random fees to `np.nan`. Hint: Pick positions with `np.random.choice(150, size=8, replace=False)`
.</p>"""
import numpy as np

np.random.seed(11)

member_id = np.arange(1, 151)

age = np.random.randint(18, 61, 150)

plan_months = np.random.choice(
    [1, 3, 6, 12],
    size=150,
    p=[0.4, 0.3, 0.2, 0.1]
)

monthly_fee = np.random.choice(
    [800.0, 1200.0, 1500.0],
    size=150
)

visits = np.random.randint(0, 31, 150)

bad_visits = np.random.choice(150, size=8, replace=False)
visits[bad_visits] = -1

bad_fees = np.random.choice(150, size=5, replace=False)
monthly_fee[bad_fees] = np.nan

print("Member ID:", member_id[:10])
print("Age:", age[:10])
print("Plan Months:", plan_months[:10])
print("Monthly Fee:", monthly_fee[:10])
print("Visits:", visits[:10])

print("Data Created Successfully!")

"""2.
<p>Clean the gym arrays in 'gym_numpy_case.ipynb' into `visits_clean` and `fee_clean`: convert visits to float, turn the -1 values
into `np.nan`, fill the missing visits and fees with the `np.nanmean()` of their valid values using `np.where()`, and round 
`visits_clean` with `np.round()`. Print how many values you repaired in each array and assert that `np.isnan()` finds nothing
left. Constraint: Do not use pandas.</p>"""

visits_dirty = visits.astype(float)

visits_dirty = np.where(visits_dirty == -1, np.nan, visits_dirty)

visits_count = np.isnan(visits_dirty).sum()
fee_count = np.isnan(monthly_fee).sum()

visits_clean = np.where(
    np.isnan(visits_dirty),
    np.nanmean(visits_dirty),
    visits_dirty
)

fee_clean = np.where(
    np.isnan(monthly_fee),
    np.nanmean(monthly_fee),
    monthly_fee
)

visits_clean = np.round(visits_clean)

print("Visits Repaired:", visits_count)
print("Fees Repaired:", fee_count)


assert np.isnan(visits_clean).any() == False
assert np.isnan(fee_clean).any() == False

print("All Missing Values Cleaned!")
print("All Assertions Passed!")
"""3.
<p>Calculate the revenue figures in 'gym_numpy_case.ipynb': `plan_total` as `fee_clean * plan_months` with a 10% discount on
12-month plans and 5% on 6-month plans using nested `np.where()`, `cost_per_visit` as `fee_clean` divided by `visits_clean`,
and `active = visits_clean >= 8`. Print the total revenue and the percentage of active members to one decimal. Hint: Divide 
by `np.clip(visits_clean, 1, None)` so members with 0 visits do not cause a divide-by-zero warning.</p>"""

plan_total = fee_clean * plan_months

plan_total = np.where(
    plan_months == 12,
    plan_total * 0.90,
    np.where(
        plan_months == 6,
        plan_total * 0.95,
        plan_total
    )
)

cost_per_visit = fee_clean / np.clip(visits_clean, 1, None)

active = visits_clean >= 8

total_revenue = np.sum(plan_total)

active_percentage = np.mean(active) * 100

print("Total Revenue:", total_revenue)
print("Active Members:", np.sum(active))
print("Active Members Percentage:", round(active_percentage, 1), "%")

print("Cost Per Visit:", cost_per_visit[:10])
print("Revenue Calculated Successfully!")


"""4.
<p>Finish 'gym_numpy_case.ipynb' with a summary report: build `plan_summary` of shape (4, 4) with one row per value of `np.unique
(plan_months)` holding plan length, member count, mean visits rounded to 1 decimal and total `plan_total`, using Boolean masks
inside a loop, and print it as a formatted table. Also print the 25th, 50th and 75th `np.percentile()` of `visits_clean` and the
ids of the 5 most frequent visitors using `np.argsort()`. Run Restart & Run All and submit.</p>
"""
unique_plans = np.unique(plan_months)

plan_summary = np.zeros((4, 4))

for i, plan in enumerate(unique_plans):

  
    mask = plan_months == plan

    plan_summary[i] = [
        plan,
        np.sum(mask),
        np.round(np.mean(visits_clean[mask]), 1),
        np.sum(plan_total[mask])
    ]

print("GYM PLAN SUMMARY")
print("-" * 65)

print(f"{'Plan':<12}{'Members':<12}{'Mean Visits':<15}{'Total Revenue':<15}")

for row in plan_summary:
    print(f"{int(row[0]):<12}{int(row[1]):<12}{row[2]:<15.1f}{row[3]:<15.2f}")

percentiles = np.percentile(visits_clean, [25, 50, 75])

print("\nVisit Percentiles:")
print("25th Percentile:", percentiles[0])
print("50th Percentile:", percentiles[1])
print("75th Percentile:", percentiles[2])

top_positions = np.argsort(visits_clean)[::-1][:5]

print("\nTop 5 Frequent Visitors:")
print(member_id[top_positions])

print("Their Visits:")
print(visits_clean[top_positions])

print("\nAll Tasks Completed Successfully!")