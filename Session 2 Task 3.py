import numpy as np 

fee_slabs = np.linspace(1000,5000,5)
late_fee_ladder = np.logspace(0,4,5,base=2)
fee_inr = np.random.choice(fee_slabs,size=40)

print(f"fee slabs:",fee_slabs)
print(f"late fee ladder:",late_fee_ladder)
print(f"fee inr:",fee_inr.shape)