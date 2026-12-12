# `kinematics_core`

Pure Python / NumPy library implementing 3D rigid-body orientation math (**ZYX Euler angles ↔ Unit Quaternions ↔ SO(3) Rotation Matrices**) with explicit gimbal-lock handling and **4-DOF robotic manipulator forward kinematics**. Requires **no ROS 2 or C++ toolchain**.

## Kinematic Chain (`forward_kinematics.py`)

```mermaid
flowchart TB
    BASE["Base Frame<br/>Origin (0, 0, 0)"] --> J1["Joint 1: Rz(j1) @ Tx(L)<br/>Revolute about Z"]
    J1 --> J2["Joint 2: Rx(j2) @ Tx(L)<br/>Revolute about X"]
    J2 --> J3["Joint 3: Rz(j3) @ Tx(L)<br/>Revolute about Z"]
    J3 --> J4["Joint 4: Rx(j4) @ Tx(L)<br/>Revolute about X"]
    J4 --> EE["End-Effector Pose<br/>T_total = T1 T2 T3 T4"]
```

## Mathematical Formulation

### 1. Orientation Conversions (`euler_quat_utils.py`)
- **Convention:** Intrinsic ZYX (`yaw -> pitch -> roll`) mapped to unit quaternion $q = [w, x, y, z]$ with automatic unit-norm normalization and zero-norm guard (`norm < 1e-6` raises `ValueError`).
- **Gimbal-Lock Protection:** When $|\sin(\text{pitch})| \ge 1 - 10^{-6}$ (pitch $\approx \pm 90^\circ$), standard `atan2` roll/yaw extraction loses a degree of freedom. `RotationConverter.quaternion_to_euler()` detects the singularity, pins `roll = 0` by convention, and solves yaw directly via $\pm 2\operatorname{atan2}(x, w)$.
- **SO(3) Matrix Extraction:** `quaternion_to_rotation_matrix()` outputs an orthonormal $3 \times 3$ rotation matrix ($R^T R = I$, $\det(R) = +1$).

### 2. 4-DOF Forward Kinematics (`forward_kinematics.py`)
- Models four perpendicular revolute joints alternating `Z - X - Z - X`, with each link extending length $L$ along its local `+X` axis:
  $$T_{\text{total}} = (R_z(j_1) T_x(L)) \cdot (R_x(j_2) T_x(L)) \cdot (R_z(j_3) T_x(L)) \cdot (R_x(j_4) T_x(L))$$
- Exposes both `forward_kinematics(j1, j2, j3, j4, L)` (radians) and `forward_kinematics_degrees(...)` (degrees), returning `(position_xyz, T_total)`.

## Usage & Verification

```python
from kinematics_core import RotationConverter, forward_kinematics_degrees

q = RotationConverter.euler_to_quaternion(30, 45, 60, degrees=True)
roll, pitch, yaw = RotationConverter.quaternion_to_euler(q, degrees=True)

pos, T = forward_kinematics_degrees(90, 0, 0, 0, L=0.5)
# pos -> [0.0, 2.0, 0.0]
```

Run unit tests from repository root:
```bash
PYTHONPATH=packages/kinematics_core/src pytest -v
```
