import numpy as np 

np.random.seed(42)

Roll_no = np.arange(101,141)
Marks = np.random.randint(35,101,size=(40,5))
Attendance_pct = np.random.randint(60,101,size=40)
Batch_time = np.random.choice(["Morning","Evening","Weekend"],size=40,p=[0.5,0.3,0.2])


print(f"Roll NO : ",Roll_no.shape)
print(f"Marks:",Marks.shape)
print(f"Attendance_pct:",Attendance_pct.shape)
print(f"Batch",Batch_time.shape)
