"""Unit and structural verification tests for ros2-robotics-toolkit."""

import py_compile
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import pytest
from kinematics_core import (
    RotationConverter,
    forward_kinematics,
    forward_kinematics_degrees,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_euler_quaternion_roundtrip_and_orthogonality():
    angles = (30.0, 45.0, 60.0)
    q = RotationConverter.euler_to_quaternion(*angles, degrees=True)
    assert np.isclose(np.linalg.norm(q), 1.0)

    recovered = RotationConverter.quaternion_to_euler(q, degrees=True)
    assert np.allclose(recovered, angles, atol=1e-5)

    rot = RotationConverter.quaternion_to_rotation_matrix(q)
    assert np.allclose(rot.T @ rot, np.eye(3), atol=1e-6)
    assert np.isclose(np.linalg.det(rot), 1.0, atol=1e-6)


def test_gimbal_lock_and_zero_quaternion_guard():
    q = RotationConverter.euler_to_quaternion(45.0, 90.0, 45.0, degrees=True)
    roll, pitch, _ = RotationConverter.quaternion_to_euler(q, degrees=True)
    assert np.isclose(pitch, 90.0, atol=1e-4)
    assert np.isclose(roll, 0.0)

    with pytest.raises(ValueError):
        RotationConverter.normalize_quaternion([0.0, 0.0, 0.0, 0.0])


def test_4dof_forward_kinematics():
    # Home pose (all joints 0): 4 links of length L along +X -> (4L, 0, 0)
    pos, transform = forward_kinematics_degrees(0, 0, 0, 0, L=1.0)
    assert np.allclose(pos, [4.0, 0.0, 0.0], atol=1e-6)
    assert np.allclose(transform[:3, :3], np.eye(3), atol=1e-6)

    # 90 deg rotation around base Z maps +X to +Y -> (0, 4L, 0)
    pos_90, _ = forward_kinematics_degrees(90, 0, 0, 0, L=0.5)
    assert np.allclose(pos_90, [0.0, 2.0, 0.0], atol=1e-6)

    # Radian & degree entry points agree
    pos_rad, _ = forward_kinematics(np.pi / 4, np.pi / 6, np.pi / 3, np.pi / 4, L=1.0)
    pos_deg, _ = forward_kinematics_degrees(45, 30, 60, 45, L=1.0)
    assert np.allclose(pos_rad, pos_deg, atol=1e-6)


def test_behavior_tree_xml_is_well_formed():
    xml_path = REPO_ROOT / "packages" / "bt_task_planner" / "tree.xml"
    tree = ET.parse(xml_path)
    root = tree.getroot()
    assert root.tag == "root"
    assert root.find("BehaviorTree") is not None


def test_ros2_python_packages_compile_cleanly():
    py_files = list((REPO_ROOT / "packages" / "ros2_vision_bridge").rglob("*.py")) + list(
        (REPO_ROOT / "packages" / "ros2_turtlebot_nav" / "turtlebot_control").rglob("*.py")
    )
    assert len(py_files) >= 6
    for py_file in py_files:
        py_compile.compile(str(py_file), doraise=True)
