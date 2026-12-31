"""
1.
<p>Open 'society_water_manip.ipynb' with `water_kl` (12 x 20) from your 'society_water.ipynb' notebook, create Wing B readings
`water_b` with `np.random.randint(8, 41, size=(12, 15))` after `np.random.seed(7)`, and merge both wings into `society_all` of 
shape (12, 35) with `np.hstack()`. Assert it equals `np.concatenate((water_kl, water_b), axis=1)` using `np.array_equal()`.
Hint: If you missed the last session, build `water_kl` with `np.random.seed(42)` and `np.random.randint(8, 41, size=(12, 20))`
</p>
"""

import numpy as np

np.random.seed(42)

water_kl = np.random.randint(8, 41, size=(12, 20))

np.random.seed(7)

water_b = np.random.randint(8, 41, size=(12, 15))

society_all = np.hstack((water_kl, water_b))

# Step 4: Print shapes
print("Wing A Shape:", water_kl.shape)
print("Wing B Shape:", water_b.shape)
print("Society All Shape:", society_all.shape)

assert np.array_equal(
    society_all,
    np.concatenate((water_kl, water_b), axis=1)
)

print("Arrays are Equal!")
print("All Assertions Passed!")

print("=============================================================================")

"""
2.
<p>Compare stacking with concatenation in 'society_water_manip.ipynb': after `np.random.seed(8)`, create `electricity_kwh` with 
`np.random.randint(100, 401, size=(12, 20))`, then `usage_rows` with `np.vstack()` (24, 20) and `usage_cube` with `np.dstack()` 
(12, 20, 2) of `water_kl` and `electricity_kwh`. Assert the shapes, that `usage_rows` equals `np.concatenate(..., axis=0)`, and
 that `usage_cube` has `ndim` 3 while the inputs have 2.</p
"""

np.random.seed(8)
electricity_kwh = np.random.randint(100, 401, size=(12, 20))

usage_rows = np.vstack((water_kl, electricity_kwh))

usage_cube = np.dstack((water_kl, electricity_kwh))

print("Usage Rows:", usage_rows.shape)
print("Usage Cube:", usage_cube.shape)

assert usage_rows.shape == (24, 20)
assert usage_cube.shape == (12, 20, 2)

assert np.array_equal(
    usage_rows,
    np.concatenate((water_kl, electricity_kwh), axis=0)
)

print("All Assertions Passed!")
"""
3.
<p>Split `society_all` in 'society_water_manip.ipynb' by flats into five equal blocks of 7 flats with `np.split(society_all, 5,
axis=1)`, and into four uneven blocks with `np.array_split(society_all, 4, axis=1)`. Print the shape of every block and assert
that the last `np.array_split()` block has 8 flats. Hint: `np.split()` raises an error when the parts cannot be equal, but
`np.array_split()` accepts it.</p>
"""
society_all = np.hstack((water_kl, water_b))

equal_blocks = np.split(society_all, 5, axis=1)

print("Equal Blocks:")
for block in equal_blocks:
    print(block.shape)

uneven_blocks = np.array_split(society_all, 4, axis=1)

print("\nUneven Blocks:")
for block in uneven_blocks:
    print(block.shape)

assert uneven_blocks[-1].shape[1] == 8

print("All Assertions Passed!")

"""
4.
<p>Finish 'society_water_manip.ipynb' by editing a safe copy: create `society_edit = society_all.copy()`, remove the 5th flat's
column with `np.delete()`, insert a column of 20s for a new flat at position 4 with `np.insert()`, and append a 13th month row,
a copy of the March row, with `np.append()`. Assert the shape is (13, 35) and `society_all` is unchanged, then set `peek =
society_all.view()`, set `peek[0, 0] = 99` and assert `society_all[0, 0]` is 99. Hint: For `np.append(..., axis=0)`, pass the 
March row as 2D with `society_edit[-1:]`.</p>
"""

original_society = society_all.copy()

society_edit = society_all.copy()

society_edit = np.delete(society_edit, 4, axis=1)

new_flat = np.full((12, 1), 20)
society_edit = np.insert(society_edit, 4, new_flat, axis=1)

march_row = society_edit[-1:].copy()

society_edit = np.append(society_edit, march_row, axis=0)

print("Society Edit Shape:", society_edit.shape)

assert society_edit.shape == (13, 35)

assert np.array_equal(society_all, original_society)

print("Copy Assertions Passed!")

peek = society_all.view()

peek[0, 0] = 99


assert society_all[0, 0] == 99

print("View Assertion Passed!")
print("All Assertions Passed!")