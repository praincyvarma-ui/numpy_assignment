# task 1
"""<p>Generate a dataset of 500 trips for a fictional Ahmedabad auto-rickshaw operator in 'auto_trips_ops.ipynb' after `np.random.
seed(42)`: `trip_id` from 1 to 500, `distance_km` as `np.random.rand(500) * 24 + 1`, `wait_min` with `np.random.randint
(0, 16, 500)`, `hour` with `np.random.randint(6, 24, 500)` and `surge_level` with `np.random.randint(0, 4, 500)`. Print the
shape of each array.</p>"""

import numpy as np

np.random.seed(42)

trip_id = np.arange(1,501)

distance_km = np.random.rand(500)*24 +1

wait_min = np.random.randint(0, 16, 500)

hour = np.random.randint(6, 24, 500)

surge_level = np.random.randint(0, 4, 500)

print("Trip ID Shape:", trip_id.shape)
print("Distance Shape:", distance_km.shape)
print("Wait Time Shape:", wait_min.shape)
print("Hour Shape:", hour.shape)
print("Surge Level Shape:", surge_level.shape)

"""
2.
<p>Calculate `fare_inr` in 'auto_trips_ops.ipynb' as `(20 + 12 * distance_km + 1.5 * wait_min) * 1.1 ** surge_level`, then 
`driver_pay` as `fare_inr - fare_inr / 5` after a 20% commission, and `zone` with `distance_km // 5` and `km_in_zone` with 
`distance_km % 5`. Print the first 5 values of each. Constraint: Do not use any loop.</p>
"""

fare_inr = (20 + 12 * distance_km + 1.5 * wait_min) * 1.1 ** surge_level

driver_pay = fare_inr - fare_inr / 5

zone = distance_km // 5

km_in_zone =distance_km % 5

print("fare_inr_5_value:",fare_inr[:5])
print("driver_pay:",driver_pay[:5])
print("zone:",zone[:5])
print("km_in_zone:",km_in_zone[:5])

"""
3.
<p>Create five Boolean masks in 'auto_trips_ops.ipynb': `long_trip` (`distance_km > 15`), `short_trip` (`distance_km <= 3`),
`no_wait` (`wait_min == 0`), `surged` (`surge_level != 0`) and `peak_hour` (hour 8 to 10 or 17 to 20), built with `np.logical_and
()` and `np.logical_or()`. Print each mask's count with `.sum()`, plus the number of `long_trip` trips that are not `peak_hour`, 
using `np.logical_not()`.</p>"""

long_trip = distance_km > 15

short_trip =distance_km <= 3

no_wait = wait_min == 0

surged = surge_level != 0

morning_peak = np.logical_and(hour >= 8 , hour <= 10)

evening_peak = np.logical_and(hour >= 17 , hour <= 20)

peak_hour = np.logical_or(morning_peak , evening_peak)

print("long trip:",long_trip.sum())
print("short trip:",short_trip.sum())
print("no wait:",no_wait.sum())
print("surged :",surged.sum())
print("peak hour:",peak_hour.sum())

long_not_peak = np.logical_and(
    long_trip,
    np.logical_not(peak_hour)
)

print("Long Trips outside Peak Hours:", long_not_peak.sum())


"""4.
<p>Finish 'auto_trips_ops.ipynb' by comparing three tariff plans with broadcasting: reshape `distance_km` to (500, 1), build `
rate_per_km` as `np.array([10, 12, 14]).reshape(1, 3)` and `base_fare` as `np.array([[30, 20, 10]])`, and create `plan_fares` of
shape (500, 3). Print the total revenue of each plan with `plan_fares.sum(axis=0)`, assert the shape, run Restart & Run All and
submit. Hint: A (500, 1) array and a (1, 3) array broadcast to (500, 3).</p>
"""

distance_col = distance_km.reshape(500 ,1)

rate_per_km = np.array([10, 12, 14]).reshape(1, 3)

base_rate = np.array([[10,20,10]])

plan_fares = (distance_col * rate_per_km) + base_rate

print ("plan fares:",plan_fares.shape)

total_revenue = plan_fares.sum(axis=0)

print("total revenue of eack plan:",total_revenue)

assert plan_fares.shape == (500, 3)

print("shape varified successfully ")


