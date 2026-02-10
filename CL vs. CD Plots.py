import numpy as np
from scipy.optimize import fsolve
import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Times New Roman"

# Aircraft Parameters
b = 35                      # Span 
S_ref = 428.5               # ft^2 Reference Wing Area
S_wet = 2072.815            # ft^2 Wetted Surface Area
S_flap = S_ref * 1.055      # Accounting that Single-Slotted Flap deployment increases planform Surface Area by roughly ~5%
AR_clean = (b**2) / S_ref   # Aspect Ratio w/ no flaps
AR_flap = (b**2) / S_flap     
T = 43000                   # lbs (Thrust) 
W_max = 63516               # lbs (MTOW strike payload)
W_Load = W_max / S_ref      # Wing Load lbs/ft^2
T_W = T / W_max             # Thrust-to-Weight Ratio

#e = (4.61*(1-0.045*((AR_clean)**0.68)) * (np.cos(np.deg2rad(35)) ** 0.15)) - 3.1            # Oswald Efficiency Factor (Raymer Eqn 12.49)
e = 0.825
e_TO = 0.75
e_landing = 0.70
e_flap =(4.61*(1-0.045*((AR_flap)**0.68)) * (np.cos(np.deg2rad(35)) ** 0.15)) - 3.1         # 35 degrees = LE Sweep Angle
K_clean = 1 / (np.pi * AR_clean * e)                                  
K_TO = 1 / (np.pi * AR_flap * e_TO)
K_landing = 1 / (np.pi * AR_flap * e_landing)

CD0_clean = 0.01378 # Aircraft Parasitic Drag, No Flaps, No Landing Gear

# Traditionally, F/A-18 has 3 Flap Settings (AUTO, HALF, FULL) for the following conditions (Cruise, Takeoff, Landing) respectively.
# The following is the deflection angles associated with each flap configuration:
# AUTO = 0 - 17 degrees
# HALF = ~ 30 degrees
# FULL = ~ 45 degrees

CD_flap_auto = 0.02     # Not Including, assuming cruise flap 0 degrees
CD_flap_half = 0.015
CD_flap_full = 0.055
CD0_gear = CD0_clean + 0.025      # OpenVSP Parasitic Drag Estimation w/ Aircraft + Landing Gear
#CD0_gear = 0.04

# Total CD of Aircraft for all 5 Configurations
CL_clean = np.linspace(-1, 2, num=100)
CL_TO = np.linspace(-1.5, 2.5, num=100)
CL_Landing = np.linspace(-3, 3, num=100)

# Drag Polar for each configuration CD0 + CD_Flap + CD_Induced
CD_clean = CD0_clean + (K_clean*(CL_clean**2))                    # Clean, Cruise
CD_TO_GD = CD0_gear + CD_flap_half + (K_TO*(CL_TO**2))          # Takeoff Flaps, Gear Down
CD_TO_GU = CD0_clean + CD_flap_half + (K_TO*(CL_TO**2))         # Takeoff Flaps, Gear Up
CD_L_GD = CD0_gear + CD_flap_full + (K_landing*(CL_Landing**2))      # Landing Flaps, Gear Down
CD_L_GU = CD0_clean + CD_flap_full + (K_landing*(CL_Landing**2))     # Landing Flaps, Gear Up

# Values for Debugging 
#print(CD_clean)
#print(CD_TO_GD)
#print(CD_TO_GU)
#print(CD_L_GD)
#print(CD_L_GU)

plt.plot(CD_clean, CL_clean, label="Clean, Cruise")
plt.plot(CD_TO_GU, CL_TO, label="Takeoff Flaps + Gear Up")
plt.plot(CD_TO_GD, CL_TO, label="Takeoff Flaps + Gear Down")
plt.plot(CD_L_GU, CL_Landing, label="Landing Flaps + Gear Up")
plt.plot(CD_L_GD, CL_Landing, label="Landing Flaps + Gear Down")

plt.xlim(0,1)
plt.xticks(np.arange(0, 1.1, 0.1))
plt.yticks(np.arange(-2, 3.5, 0.5))
plt.ylim(-2,3)
plt.xlabel("$C_D$")
plt.ylabel("$C_L$")
plt.title("Drag Polar for F/A-24 Hyper-Hornet")
plt.legend()
plt.grid(True)

plt.show()