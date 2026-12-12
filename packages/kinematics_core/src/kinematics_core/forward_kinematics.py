"""
Forward Kinematics for 4-DOF Robot Arm with Perpendicular Revolute Joints
Corrected version based on the robot having rotation axes:
J1 = Z-axis
J2 = X-axis
J3 = Z-axis
J4 = X-axis

All links extend along the local +X axis after rotation.
"""

import numpy as np


# -----------------------------
# Rotation matrices
# -----------------------------
def rotation_matrix_z(theta):
    return np.array(
        [
            [np.cos(theta), -np.sin(theta), 0, 0],
            [np.sin(theta), np.cos(theta), 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1],
        ]
    )


def rotation_matrix_x(theta):
    return np.array(
        [
            [1, 0, 0, 0],
            [0, np.cos(theta), -np.sin(theta), 0],
            [0, np.sin(theta), np.cos(theta), 0],
            [0, 0, 0, 1],
        ]
    )


# -----------------------------
# Translation Matrix
# -----------------------------
def translation_x(L):
    return np.array([[1, 0, 0, L], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])


# -----------------------------
# Forward Kinematics
# -----------------------------
def forward_kinematics(j1, j2, j3, j4, L=1.0):
    """
    Geometry (correct):
    - J1 rotates about Z
    - J2 rotates about X
    - J3 rotates about Z
    - J4 rotates about X

    Each link extends along the LOCAL X-axis.
    So each joint transform = R(axis) @ Tx(L)
    """

    T1 = rotation_matrix_z(j1) @ translation_x(L)
    T2 = rotation_matrix_x(j2) @ translation_x(L)
    T3 = rotation_matrix_z(j3) @ translation_x(L)
    T4 = rotation_matrix_x(j4) @ translation_x(L)

    T_total = T1 @ T2 @ T3 @ T4
    position = T_total[0:3, 3]

    return position, T_total


def forward_kinematics_degrees(j1_deg, j2_deg, j3_deg, j4_deg, L=1.0):
    j1 = np.deg2rad(j1_deg)
    j2 = np.deg2rad(j2_deg)
    j3 = np.deg2rad(j3_deg)
    j4 = np.deg2rad(j4_deg)
    return forward_kinematics(j1, j2, j3, j4, L)


if __name__ == "__main__":
    print("=" * 70)
    print("4-DOF Robot Arm Forward Kinematics - Test Cases (Corrected Version)")
    print("=" * 70)

    # Test Case 1: Home position (all joints at 0)
    print("\nTest 1: Home Position (all joints at 0°)")
    print("-" * 70)
    pos, T = forward_kinematics_degrees(0, 0, 0, 0, L=1.0)
    print("Joint angles: j1=0°, j2=0°, j3=0°, j4=0°")
    print(f"End-effector position: x={pos[0]:.4f}m, y={pos[1]:.4f}m, z={pos[2]:.4f}m")

    # Test Case 2: Base rotation only
    print("\nTest 2: Base Rotation (j1=90°)")
    print("-" * 70)
    pos, T = forward_kinematics_degrees(90, 0, 0, 0, L=1.0)
    print("Joint angles: j1=90°, j2=0°, j3=0°, j4=0°")
    print(f"End-effector position: x={pos[0]:.4f}m, y={pos[1]:.4f}m, z={pos[2]:.4f}m")

    # Test Case 3: Second joint rotation
    print("\nTest 3: Second Joint (j2=45°)")
    print("-" * 70)
    pos, T = forward_kinematics_degrees(0, 45, 0, 0, L=1.0)
    print("Joint angles: j1=0°, j2=45°, j3=0°, j4=0°")
    print(f"End-effector position: x={pos[0]:.4f}m, y={pos[1]:.4f}m, z={pos[2]:.4f}m")

    # Test Case 4: Multiple joints
    print("\nTest 4: Multiple Joints Active")
    print("-" * 70)
    pos, T = forward_kinematics_degrees(30, 45, 60, 30, L=1.0)
    print("Joint angles: j1=30°, j2=45°, j3=60°, j4=30°")
    print(f"End-effector position: x={pos[0]:.4f}m, y={pos[1]:.4f}m, z={pos[2]:.4f}m")

    # Test Case 5: Different link length
    print("\nTest 5: Different Link Length (L=0.5m)")
    print("-" * 70)
    pos, T = forward_kinematics_degrees(0, 0, 0, 0, L=0.5)
    print("Joint angles: j1=0°, j2=0°, j3=0°, j4=0°")
    print(f"End-effector position: x={pos[0]:.4f}m, y={pos[1]:.4f}m, z={pos[2]:.4f}m")

    # Test Case 6: Using radians directly
    print("\nTest 6: Using Radians Directly")
    print("-" * 70)
    pos, T = forward_kinematics(np.pi / 4, np.pi / 6, np.pi / 3, np.pi / 4, L=1.0)
    print(
        f"Joint angles (rad): j1={np.pi / 4:.4f}, j2={np.pi / 6:.4f}, "
        f"j3={np.pi / 3:.4f}, j4={np.pi / 4:.4f}"
    )
    print(f"End-effector position: x={pos[0]:.4f}m, y={pos[1]:.4f}m, z={pos[2]:.4f}m")

    print("\n" + "=" * 70)
    print("Testing Complete!")
    print("=" * 70)
