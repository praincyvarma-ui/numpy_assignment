"""
1.
<p>Create a dirty meter register in 'society_water_clean.ipynb': rebuild `society_all` (12 x 35) from your 'society_water_manip.
ipynb' notebook as floats using `np.array(society_all, dtype=float)` into `society_dirty`, then after `np.random.seed(3)` set read
ings to `np.nan` where `np.random.rand(12, 35) < 0.05` and set three readings of your choice to `np.inf`. Print the counts from 
`np.isnan()`, `np.isinf()` and `np.isfinite()` and assert the three counts add up to 420. Hint: If you missed the last sessions,
hstack a (12, 20) array (seed 42, `randint(8, 41)`) and a (12, 15) array (seed 7, same range).</p>"""

import numpy as np

np.random.seed(42)
water_a = np.random.randint(8, 41, size=(12, 20))

np.random.seed(7)
water_b = np.random.randint(8, 41, size=(12, 15))

society_all = np.hstack((water_a, water_b))

society_dirty = np.array(society_all, dtype=float)

np.random.seed(3)
society_dirty[np.random.rand(12, 35) < 0.05] = np.nan

society_dirty[0, 0] = np.inf
society_dirty[1, 1] = np.inf
society_dirty[2, 2] = np.inf

nan_count = np.isnan(society_dirty).sum()
inf_count = np.isinf(society_dirty).sum()
finite_count = np.isfinite(society_dirty).sum()

print("NaN Count:", nan_count)
print("Infinity Count:", inf_count)
print("Finite Count:", finite_count)

assert nan_count + inf_count + finite_count == 420

print("All Assertions Passed!")
"""2.
<p>Repair `society_dirty` in 'society_water_clean.ipynb': turn every `np.inf` into `np.nan` with `np.where(np.isinf(...), np.nan,
 ...)`, print `np.mean()` of the whole array and then `np.nanmean()`, `np.nanstd()` with `ddof=0` and `np.nansum()`, and fill each
missing reading with the `np.nanmean(..., axis=0)` of its flat to create `society_clean`. Assert that `np.isnan(society_clean).
any()` is False. Hint: `np.where(np.isnan(x), col_means, x)` broadcasts a (35,) array across all 12 rows.</p>"""

society_dirty = np.where(
    np.isinf(society_dirty),
    np.nan,
    society_dirty
)


print("Mean:", np.mean(society_dirty))

print("Nan Mean:", np.nanmean(society_dirty))
print("Nan Std:", np.nanstd(society_dirty, ddof=0))
print("Nan Sum:", np.nansum(society_dirty))

col_means = np.nanmean(society_dirty, axis=0)

society_clean = np.where(
    np.isnan(society_dirty),
    col_means,
    society_dirty
)

assert np.isnan(society_clean).any() == False

print("All Missing Values Repaired!")
print("All Assertions Passed!")
"""3.
<p>Rank the flats in 'society_water_clean.ipynb': create `flat_no_all` as flats 101 to 120 followed by 201 to 215, clip 
`society_clean` to the range 8 to 40 with `np.clip()` into `society_clip`, calculate `flat_total = society_clip.sum(axis=0)`,
and print the 5 highest totals from `np.sort()` and the flat numbers of those 5 flats using `np.argsort()`. Hint: `np.argsort
flat_total)[::-1][:5]` gives the positions of the 5 largest totals.</p>"""

flat_no_all = np.concatenate((
    np.arange(101, 121),
    np.arange(201, 216)
))

society_clip = np.clip(society_clean, 8, 40)

flat_total = society_clip.sum(axis=0)

top_5 = np.sort(flat_total)[::-1][:5]

print("Top 5 Highest Totals:")
print(top_5)

top_positions = np.argsort(flat_total)[::-1][:5]


print("Top 5 Flat Numbers:")
print(flat_no_all[top_positions])
"""4.
<p>Finish 'society_water_clean.ipynb' with a bill-slab array: create `slab` from `flat_total` with nested `np.where()` (1 if the 
yearly total is below 250, 2 if below 320, otherwise 3), print `np.unique(slab, return_counts=True)`, the flat numbers in slab 3
using `np.nonzero(slab == 3)`, and `np.any(slab == 3)`, and assert `np.all(np.isfinite(society_clip))`. Run Restart & Run All
and submit.</p>
"""
slab = np.where(
    flat_total < 250,
    1,
    np.where(flat_total < 320, 2, 3)
)

print("Slab and Counts:")
print(np.unique(slab, return_counts=True))

slab3_positions = np.nonzero(slab == 3)[0]

print("Slab 3 Flat Numbers:")
print(flat_no_all[slab3_positions])

print("Any Slab 3:", np.any(slab == 3))

assert np.all(np.isfinite(society_clip))

print("All Assertions Passed!")