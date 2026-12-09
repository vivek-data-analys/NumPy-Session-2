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


print('---------------------------------------------------------------')


coaching_arr = []

pass_mark_grid = np.ones((40 ,5))* 35
grace_marks = np.zeros(40)
scratch = np.empty((40,5))
subject_picker = np.eye(5)
subject_ids = np.identity(5)

print(f"pass mark gird:",pass_mark_grid.shape)
print(f"grace marks:",grace_marks.shape)
print(f"scratch",scratch.shape)
print(f"Subject Picker:",subject_picker.shape)
print(f"Subject ids:",subject_ids.shape)