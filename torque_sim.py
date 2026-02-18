import numpy as np
import matplotlib.pyplot as plt

g = 9.81  # gravity (m/s^2)

def calculate_knee_torque(body_mass, load_mass, leg_length):
    """
    Simplified static torque model at the knee.
    Assumes load held at full leg extension.
    """
    total_mass = body_mass + load_mass
    force = total_mass * g
    torque = force * leg_length
    return torque

def actuator_force_required(torque, moment_arm):
    """
    Calculates actuator force based on moment arm.
    """
    return torque / moment_arm

def simulate():
    body_mass = float(input("Body mass (kg): "))
    load_mass = float(input("Load mass (kg): "))
    leg_length = float(input("Leg length (m): "))
    moment_arm = float(input("Actuator moment arm (m): "))

    torque = calculate_knee_torque(body_mass, load_mass, leg_length)
    actuator_force = actuator_force_required(torque, moment_arm)

    print(f"\nKnee Torque: {torque:.2f} Nm")
    print(f"Required Actuator Force: {actuator_force:.2f} N")

    loads = np.linspace(0, 100, 50)
    torques = [calculate_knee_torque(body_mass, l, leg_length) for l in loads]

    plt.plot(loads, torques)
    plt.xlabel("Load Mass (kg)")
    plt.ylabel("Knee Torque (Nm)")
    plt.title("Torque vs Load")
    plt.grid()
    plt.show()

if __name__ == "__main__":
    simulate()
