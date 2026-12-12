import numpy as np


class RotationConverter:
    """A class for Euler ↔ Quaternion conversion with edge case handling (ZYX order)."""

    @staticmethod
    def normalize_quaternion(q):
        q = np.array(q, dtype=float)
        norm = np.linalg.norm(q)
        if norm < 1e-6:
            raise ValueError("Quaternion norm too close to zero")
        return q / norm

    @staticmethod
    def euler_to_quaternion(roll, pitch, yaw, degrees=False):
        if degrees:
            roll, pitch, yaw = np.deg2rad([roll, pitch, yaw])
        cy = np.cos(yaw * 0.5)
        sy = np.sin(yaw * 0.5)
        cp = np.cos(pitch * 0.5)
        sp = np.sin(pitch * 0.5)
        cr = np.cos(roll * 0.5)
        sr = np.sin(roll * 0.5)
        w = cr * cp * cy + sr * sp * sy
        x = sr * cp * cy - cr * sp * sy
        y = cr * sp * cy + sr * cp * sy
        z = cr * cp * sy - sr * sp * cy
        return RotationConverter.normalize_quaternion([w, x, y, z])

    @staticmethod
    def quaternion_to_euler(q, degrees=False):
        q = RotationConverter.normalize_quaternion(q)
        w, x, y, z = q
        # Roll
        sinr_cosp = 2 * (w * x + y * z)
        cosr_cosp = 1 - 2 * (x * x + y * y)
        roll = np.arctan2(sinr_cosp, cosr_cosp)
        # Pitch
        sinp = 2 * (w * y - z * x)
        if np.abs(sinp) >= 1.0 - 1e-6:
            # Gimbal lock, pitch = ±90°
            pitch = np.copysign(np.pi / 2, sinp)
            roll = 0
            yaw = 2 * np.arctan2(x, w) if sinp > 0 else -2 * np.arctan2(x, w)
            print("Gimbal lock detected: setting roll = 0 by convention.")
        else:
            pitch = np.arcsin(sinp)
            # Yaw
            siny_cosp = 2 * (w * z + x * y)
            cosy_cosp = 1 - 2 * (y * y + z * z)
            yaw = np.arctan2(siny_cosp, cosy_cosp)
        if degrees:
            roll, pitch, yaw = np.rad2deg([roll, pitch, yaw])
        return roll, pitch, yaw

    @staticmethod
    def quaternion_to_rotation_matrix(q):
        """Convert quaternion [w, x, y, z] to 3x3 rotation matrix."""
        q = RotationConverter.normalize_quaternion(q)
        w, x, y, z = q
        R = np.array(
            [
                [1 - 2 * (y**2 + z**2), 2 * (x * y - w * z), 2 * (x * z + w * y)],
                [2 * (x * y + w * z), 1 - 2 * (x**2 + z**2), 2 * (y * z - w * x)],
                [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x**2 + y**2)],
            ]
        )
        return R


def visualize_rotation(roll, pitch, yaw, degrees=False):
    """Visualize the orientation given by Euler angles (and equivalent quaternion)."""
    import matplotlib.pyplot as plt

    q = RotationConverter.euler_to_quaternion(roll, pitch, yaw, degrees=degrees)
    R = RotationConverter.quaternion_to_rotation_matrix(q)
    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111, projection="3d")
    # Draw reference axes
    origin = np.zeros(3)
    axes = np.eye(3)
    for i, color, label in zip(range(3), ["r", "g", "b"], ["X", "Y", "Z"]):
        ax.quiver(*origin, *axes[i], color=color, alpha=0.4, length=1, linewidth=3)
        ax.quiver(
            *origin, *R[:, i], color=color, alpha=1.0, length=1, linewidth=3, linestyle="dashed"
        )
        ax.text(*(R[:, i] * 1.05), label + "'", color=color)
        ax.text(*(axes[i] * 1.05), label + "₀", color=color, alpha=0.5)
    ax.set_xlim([-1.2, 1.2])
    ax.set_ylim([-1.2, 1.2])
    ax.set_zlim([-1.2, 1.2])
    ax.set_box_aspect([1, 1, 1])
    ax.set_title(f"Rotation: Roll={roll}, Pitch={pitch}, Yaw={yaw}\nQuaternion: {np.round(q, 4)}")
    plt.show()


if __name__ == "__main__":
    # Example usage for testing
    print("Euler to Quaternion (ZYX, degrees):")
    roll, pitch, yaw = 30, 45, 60
    q = RotationConverter.euler_to_quaternion(roll, pitch, yaw, degrees=True)
    print(f"Euler: {roll}, {pitch}, {yaw} → Quaternion (w, x, y, z): {np.round(q, 4)}")
    recovered = RotationConverter.quaternion_to_euler(q, degrees=True)
    print(f"Recovered Euler: {np.round(recovered, 4)}")
    try:
        visualize_rotation(roll, pitch, yaw, degrees=True)
    except ImportError:
        print("Skipping 3D plot (install matplotlib to enable visualization).")

    # Edge: Pitch 90° (gimbal lock)
    roll, pitch, yaw = 45, 90, 45
    q = RotationConverter.euler_to_quaternion(roll, pitch, yaw, degrees=True)
    print(f"\nEuler (gimbal lock): {roll}, {pitch}, {yaw} → Quaternion: {np.round(q, 4)}")
    recovered = RotationConverter.quaternion_to_euler(q, degrees=True)
    print(f"Recovered Euler: {np.round(recovered, 4)}")
    try:
        visualize_rotation(roll, pitch, yaw, degrees=True)
    except ImportError:
        print("Skipping 3D plot (install matplotlib to enable visualization).")
