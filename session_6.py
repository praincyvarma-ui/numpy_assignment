"""
1.
<p>Generate the water-use register of a fictional housing society in 'society_water.ipynb': after `np.random.seed(42)`, create
 `water_kl` with `np.random.randint(8, 41, size=(12, 20))` for 12 months (April to March) by 20 flats, `flat_no` with `np.arange
 (101, 121)` and `months` with the 12 month names. Then use basic and negative indexing to print the March reading of flat 120,
 the whole April row and the full-year readings of flat 105. Hint: Months are rows, flats are columns, and flat 105 is column
 4.</p>
"""
import numpy as np

np.random.seed(42)

water_k1 = np.random.randint(8 , 41, size =(12,20))

flat_no = np.arange(101 ,121)

months = [
     "April", "May", "June", "July", "August",
    "September", "October", "November", "December",
    "january", "february","march",
]

print("march regarding of flat 120:",water_k1[2,19])

print("whole april row :",water_k1[0, :])

print("full year regarding of flat 105 :",water_k1[: ,4])

print("=================================================")
"""
2.
<p>Cut seasonal views in 'society_water.ipynb' with slicing: `monsoon` (July to October, all flats), `first_quarter` 
(April to June, first 10 flats), `alternate_months` (every second month, using a step) and `reversed_flats` (flat order reversed
 with `::-1`). Assert their shapes are (4, 20), (3, 10), (6, 20) and (12, 20). Hint: April is row 0, so July is row 3.</p>
"""
monsoon = water_k1[3:7 , : ]

first_quarter = water_k1[0:3, 0: 10]

alternate_months =water_k1 [ : :2 , :]

reversed_flats =water_k1[ : , ::-1] 

print("Monsoon Shape:", monsoon.shape)
print("First Quarter Shape:", first_quarter.shape)
print("Alternate Months Shape:", alternate_months.shape)
print("Reversed Flats Shape:", reversed_flats.shape)


assert monsoon.shape == (4, 20)
assert first_quarter.shape == (3, 10)
assert alternate_months.shape == (6, 20)
assert reversed_flats.shape == (12, 20)

print("All Assertions Passed!")


print("==============================================")

"""
3.
<p>Pick an audit sample in 'society_water.ipynb' with fancy indexing: use a list of column positions for flats 103, 110, 115
 and 120 and a list of row positions for April, September and March to build `audit_sample` of shape (3, 4). Print it with the
 matching month names from `months` and flat numbers from `flat_no`. Hint: Index the rows first and then the columns on the 
 result, because two lists in one index pair up element by element.</p>
"""
flat_positions = [2, 9 ,14, 19]

month_positions= [0 , 5, 11 ]

audit_sample = water_k1[month_positions] [ : ,flat_positions]


print("Selected Months:",  [months[i] for i in month_positions])

print("Selected Flats:", flat_no[flat_positions])

print("Audit Sample:", audit_sample)


print("Audit Sample Shape:", audit_sample.shape)

assert audit_sample.shape == (3, 4)

print("Audit Sample Created Successfully!")

print("==========================================================")


"""
4.
<p>Finish 'society_water.ipynb' by finding heavy users: build `heavy = water_kl > 35`, print how many readings `water_kl[heavy]`
selects, print the month names and flat numbers of those readings from the one-argument `np.where(heavy)`, and create `capped_kl`
with the three-argument `np.where(water_kl > 35, 35, water_kl)`. Assert that the largest value of `capped_kl` is 35, run Restart
& Run All and submit. Hint: One-argument `np.where()` returns a tuple of row and column index arrays.</p>
"""

heavy = water_k1> 35

print("Total Heavy Readings:", water_k1[heavy].size)

row_idx, col_idx = np.where(heavy)


print("Heavy User Months:",[months[i] for i in row_idx])

print("Heavy User Flat Numbers:",flat_no[col_idx])

capped_k1 = np.where(water_k1 > 35, 35, water_k1)


print("Capped Water Readings:")
print(capped_k1)

print("Maximum Capped Value:", np.max(capped_k1))

assert np.max(capped_k1) == 35

print("All Assertions Passed!")
