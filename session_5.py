# task -1 
"""
1.
<p>Rebuild the 500 trips from your 'auto_trips_ops.ipynb' notebook in 'auto_trips_stats.ipynb' and create `fare_fn` using only
`np.multiply()`, `np.add()` and `np.power()` for the fare formula, then `driver_pay_fn` with `np.subtract()` and `np.divide()`. 
Assert with `np.allclose()` that both match your operator versions, and print how many trips have `np.mod(trip_id, 50) == 0`. 
Hint: If you missed the last session, rebuild the arrays with `np.random.seed(42)`, `np.random.rand(500) * 24 + 1` for distance 
and `randint` for wait, hour and surge level.</p>
"""

import numpy as np

np.random.seed(42)

trip_id = np.arange(1, 501)
distance_km = np.random.rand(500) * 24 + 1
wait_min = np.random.randint(0, 16, 500)
hour = np.random.randint(0, 24, 500)
surge_level = np.random.randint(0, 4, 500)

fare = distance_km * 10 + 30 + wait_min * 2 + surge_level ** 2 * 5

fare_fn = np.add(
    np.add(np.multiply(distance_km, 10), 30),
    np.add(
        np.multiply(wait_min, 2),
        np.multiply(np.power(surge_level, 2), 5)
    )
)

driver_pay = (fare - 10) * 0.80

driver_pay_fn = np.multiply(
    np.divide(np.subtract(fare_fn, 10), 1),
    0.80
)

assert np.allclose(fare, fare_fn)
assert np.allclose(driver_pay, driver_pay_fn)

print("Fare Match:", np.allclose(fare, fare_fn))
print("Driver Pay Match:", np.allclose(driver_pay, driver_pay_fn))

print("Special Trips:", np.sum(np.mod(trip_id, 50) == 0))

# task-2 
"""
2.
<p>Create `log_fare` with `np.log()`, `log10_fare` with `np.log10()` and `root_dist` with `np.sqrt(distance_km)` in 'auto_trips_
stats.ipynb', then rebuild the fares with `np.exp(log_fare)` and assert it matches `fare_fn` using `np.allclose()`. Print the 
`np.max()` of `fare_fn`, `log_fare` and `log10_fare`. Hint: `np.log()` is the natural logarithm, and `np.log10()` is base 10.</p>
"""

log_fare = np.log(fare_fn)

log10_fare = np.log10(fare_fn)

root_dist = np.sqrt(distance_km)

rebuild_fare = np.exp(log_fare)

assert np.allclose(rebuild_fare, fare_fn)

print("Fare Matched Successfully!")

print("Maximum Fare:", np.max(fare_fn))

print("Maximum Log Fare:", np.max(log_fare))

print("Maximum Log10 Fare:", np.max(log10_fare))


"""
3.
<p>Calculate the straight-line distance in km for 10 fictional auto trips in 'auto_trips_stats.ipynb' with the haversine formula.
 After `np.random.seed(5)`, build `pickup_lat`, `drop_lat` as `22.95 + 0.15 * np.random.rand(10)` and `pickup_lon`, `drop_lon`
as `72.50 + 0.15 * np.random.rand(10)`, convert with `np.radians()`, and use `np.sin()`, `np.cos()`, `np.arcsin()` and `np.sqrt()
` with Earth radius 6371. Also assert `np.degrees(np.arcsin(0.5))` is close to 30 and `np.tan(np.radians(45))` is close to 1.
 Hint: `a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2`, distance = `2 * 6371 * np.arcsin(np.sqrt(a))`.</p>
"""

import numpy as np

np.random.seed(5)

pickup_lat = 22.95 + 0.15 * np.random.rand(10)
drop_lat = 22.95 + 0.15 * np.random.rand(10)

pickup_lon = 72.50 + 0.15 * np.random.rand(10)
drop_lon = 72.50 + 0.15 * np.random.rand(10)

lat1 = np.radians(pickup_lat)
lat2 = np.radians(drop_lat)

lon1 = np.radians(pickup_lon)
lon2 = np.radians(drop_lon)

dlat = lat2 - lat1
dlon = lon2 - lon1

a = (np.sin(dlat / 2) ** 2 +
     np.cos(lat1) * np.cos(lat2) *
     np.sin(dlon / 2) ** 2)

distance_km = 2 * 6371 * np.arcsin(np.sqrt(a))

print("Pickup Latitude:", pickup_lat)
print("Drop Latitude:", drop_lat)
print("Pickup Longitude:", pickup_lon)
print("Drop Longitude:", drop_lon)

print("\nDistance in KM:")
print(distance_km)

assert np.isclose(np.degrees(np.arcsin(0.5)), 30)

assert np.isclose(np.tan(np.radians(45)), 1)

print("\nAll assertions passed!")

"""
4.
<p>Finish 'auto_trips_stats.ipynb' with a fare summary of `fare_fn`: the mean rounded to 2 decimals with `np.round()`, `np.median
()`, `np.std()` with `ddof=0`, `np.var()`, the minimum rounded down with `np.floor()`, `np.max()`, `np.sum()`, the 25th, 50th, 
75th and 90th `np.percentile()` with the 90th rounded up by `np.ceil()`, `np.cumsum()` of `fare_fn.reshape(25, 20).sum(axis=1)` 
and `np.prod()` of `[1.05, 1.10, 1.08]` yearly fare hikes. Run Restart & Run All and submit.</p>
"""

mean_fare = np.round(np.mean(fare_fn), 2)
print("Mean Fare:", mean_fare)

median_fare = np.median(fare_fn)
print("Median Fare:", median_fare)

std_fare = np.std(fare_fn, ddof=0)
print("Standard Deviation:", std_fare)

var_fare = np.var(fare_fn)
print("Variance:", var_fare)


min_fare = np.floor(np.min(fare_fn))
print("Minimum Fare:", min_fare)

max_fare = np.max(fare_fn)
print("Maximum Fare:", max_fare)

total_fare = np.sum(fare_fn)
print("Total Fare:", total_fare)

p25 = np.percentile(fare_fn, 25)
p50 = np.percentile(fare_fn, 50)
p75 = np.percentile(fare_fn, 75)
p90 = np.ceil(np.percentile(fare_fn, 90))

print("25th Percentile:", p25)
print("50th Percentile:", p50)
print("75th Percentile:", p75)
print("90th Percentile:", p90)

monthly_fare = fare_fn.reshape(25, 20).sum(axis=1)
cumulative_fare = np.cumsum(monthly_fare)

print("Cumulative Fare:", cumulative_fare)


yearly_hikes = np.array([1.05, 1.10, 1.08])
total_hike = np.prod(yearly_hikes)

print("Total Yearly Hike Factor:", total_hike)
