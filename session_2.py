"""1.
<p>Create the class register data for a fictional coaching class in 'coaching_arrays.ipynb': call `np.random.seed(42)`, then 
build `roll_no` with `np.arange(101, 141)`, `marks` as a 40 x 5 array with `np.random.randint(35, 101, size=(40, 5))`, 
`attendance_pct` with `np.random.randint(60, 101, size=40)`, and `batch` with `np.random.choice(['Morning', 'Evening', 'Weekend'],
size=40, p=[0.5, 0.3, 0.2])`. Print the shape of each array.</p>"""

import numpy as np

np.random.seed(42)

roll_no = np.arange(101, 141)

marks = np.random.randint(35, 101, size = (40, 5))

attendance_pct = np.random.randint(60, 101, size =40)

batch = np.random.choice(
    ["Morning", "Evening", "Weekend"],
    size = 40 ,
    p =[0.5,0.3,0.2],
)

print("Roll no shape:",roll_no.shape)
print("marks shape:",marks.shape)
print("attendance shape:",attendance_pct.shape)
print("batch shape:",batch.shape)

"""
2.
<p>Build the blank register templates in 'coaching_arrays.ipynb': `pass_mark_grid` as a 40 x 5 grid of 35s made with `np.ones()`,
`grace_marks` as 40 zeros with `np.zeros()`, `scratch` with `np.empty((40, 5))`, and the 5 x 5 arrays `subject_picker` with 
`np.eye(5)` and `subject_ids` with `np.identity(5)`. Print every shape. Hint: `np.empty()` returns leftover memory values, so
never read it before you assign to it.</p>"""

"""
import numpy as np

pass_mark_grid = np.ones((40, 5))* 35

grace_marks = np.zeros(40)

scratch = np.empty((40, 5))

subject_picker = np.eye(5)

subject_ids = np.identity(5)

print("Pass Mark Grid Shape:", pass_mark_grid.shape)
print("Grace Marks Shape:", grace_marks.shape)
print("Scratch Shape:", scratch.shape)
print("Subject Picker Shape:", subject_picker.shape)
print("Subject IDs Shape:", subject_ids.shape)"""


"""
3.
<p>Create the fee arrays in 'coaching_arrays.ipynb': `fee_slabs` with `np.linspace(1000, 5000, 5)`, `late_fee_ladder` with
`np.logspace(0, 4, 5, base=2)` (late fee in rupees per day), and `fee_inr`, the fee of each of the 40 students drawn from 
`fee_slabs` with `np.random.choice()`. Print `fee_slabs` and `late_fee_ladder` in full and the shape of `fee_inr`.</p>
"""

import numpy as np

fee_slabs = np.linspace(1000, 5000, 5)

late_fee_ladder = np.logspace(0, 4, 5, base=2)

fee_inr = np.random.choice(fee_slabs, size=40)

print("Fee Slabs:", fee_slabs)
print("Late Fee Ladder:", late_fee_ladder)
print("Fee INR Shape:", fee_inr.shape)


"""
4.
<p>Finish 'coaching_arrays.ipynb': call `np.random.seed(7)`, create `retest_marks` by adding `np.random.randn(40, 5) * 3` to
`marks`, and create `lucky_draw` with `np.random.rand(40)` as raffle scores. Add a last cell with `assert` checks that the shapes
of `marks`, `retest_marks` and `lucky_draw` are (40, 5), (40, 5) and (40,). Run Restart & Run All and submit the notebook.</p>


"""

np.random.seed(7)

retest_marks = marks + np.random.randn(40, 5) * 3

lucky_draw = np.random.rand(40)

print("Marks Shape:", marks.shape)
print("Retest Marks Shape:", retest_marks.shape)
print("Lucky Draw Shape:", lucky_draw.shape)
