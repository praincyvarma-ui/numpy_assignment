# task_1  numpy array and  retest marks

import numpy as np

np.random.seed(42)

marks = np.random.randint(35, 101 , size=(40,5))

retest_marks = marks + np.random.randn(40,5)*3

fee_inr = np.random.choice(np.linspace(1000,5000,5),size =40)

print("marks")

print("dimensions:",marks.ndim)
print("shape:",marks.shape)
print("Size:", marks.size)
print("Data Type:", marks.dtype)
print("Item Size:", marks.itemsize)
print("Total Bytes:", marks.nbytes)

print("\nRETEST MARKS")

print("Dimensions:", retest_marks.ndim)
print("Shape:", retest_marks.shape)
print("Size:", retest_marks.size)
print("Data Type:", retest_marks.dtype)
print("Item Size:", retest_marks.itemsize)
print("Total Bytes:", retest_marks.nbytes)


print("\nFEE INR")

print("Dimensions:", fee_inr.ndim)
print("Shape:", fee_inr.shape)
print("Size:", fee_inr.size)
print("Data Type:", fee_inr.dtype)
print("Item Size:", fee_inr.itemsize)
print("Total Bytes:", fee_inr.nbytes)

assert marks.nbytes == marks.size * marks.itemsize

assert retest_marks.nbytes == retest_marks.size * retest_marks.itemsize

assert fee_inr.nbytes == fee_inr.size * fee_inr.itemsize

print("All conditions are correct!")

# task_2    revel view and flatten copy

marks_batches = marks.reshape(4,10,5)
print("marks_shape:",marks_batches.shape)

marks_ravel =marks.ravel()
print("ravel_shape:",marks_ravel.shape)

marks_flat =marks.flatten()
print("flatten_shape:",marks_flat.shape)

original_marks =marks [0,0]

marks_ravel [0] = 0
assert marks [0,0]==0

marks [0,0]=original_marks

marks_flat [0]=0
assert marks [0,0]==original_marks

print("all assertion pased")

# Check View and Copy

print("Ravel is View:", np.shares_memory(marks, marks_ravel))

print("Flatten is Copy:", not np.shares_memory(marks, marks_flat))

# task_3   find marks.T and marks.Transpose


marks_by_subject = marks.T

print("marks_by_subject")
print("dimensions:",marks_by_subject.ndim)
print("marks_shape:",marks_by_subject.shape)

marks_subject_batch = np.transpose(marks_batches, (2,0,1))

print("marks_subjects_batch")
print("dimensions:",marks_subject_batch.ndim)
print("marks_bathes_shape:",marks_subject_batch.shape)

assert marks_by_subject.shape == (5, 40)

assert marks_subject_batch.shape == (5, 4, 10)

print("All assertions passed!")

# task_4 

seat_fees = np.resize(fee_inr, (45,))

fee_copy = fee_inr.copy()
fee_copy.resize(45, refcheck=False)

print("Seat Fees:")
print(seat_fees)
print("Size:", seat_fees.size)
print("Nbytes:", seat_fees.nbytes)

print("Fee Copy:")
print(fee_copy)
print("Size:", fee_copy.size)
print("Nbytes:", fee_copy.nbytes)

assert np.array_equal(seat_fees[40:], fee_inr[:5])

assert np.all(fee_copy[40:] == 0)

print("\nAll assertions passed!")




