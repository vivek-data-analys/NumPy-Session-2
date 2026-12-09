import numpy as np 

np.random.seed(42)

Roll_no = np.arange(101,141)
Marks = np.random.randint(35,101,size=(40,5))
Attendance_pct = np.random.randint(60,101,size=40)
Batch_time = np.random.choice(["Morning","Evening","Weekend"],size=40,p=[0.5,0.3,0.2])


np.random.seed(7)

retest_marks = Marks + np.random.rand(40,5)*3

lucky_draw = np.random.rand(40)

assert Marks.shape == (40,5)
assert retest_marks.shape == (40,5)
assert lucky_draw.shape == (40,)

print("All Shape checks passed!")