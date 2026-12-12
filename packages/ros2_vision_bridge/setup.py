import os
from glob import glob

from setuptools import setup

package_name = "ros2_image_conversion"

setup(
    name=package_name,
    version="0.0.1",
    packages=["image_conversion"],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.py")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Roushan Raj",
    maintainer_email="roushanraj6641@gmail.com",
    description="ROS2 image conversion node with grayscale/color toggle via service.",
    license="Apache License 2.0",
    entry_points={
        "console_scripts": [
            "image_conversion_node = image_conversion.image_conversion_node:main",
        ],
    },
)
