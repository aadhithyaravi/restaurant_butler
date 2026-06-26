from setuptools import find_packages, setup

package_name = "restaurant_butler"

setup(
    name=package_name,
    version="0.0.1",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages",
         ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Aadhithya Ravi",
    maintainer_email="aadhithyaxll@gmail.com",
    description="Autonomous Restaurant Butler Robot using ROS 2, Nav2 and Gazebo",
    license="Apache-2.0",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "main = restaurant_butler.main:main",
            "order_manager = restaurant_butler.order_manager:main",
            "navigation_manager = restaurant_butler.navigation_manager:main",
            "state_machine = restaurant_butler.state_machine:main",
            "confirmation_manager = restaurant_butler.confirmation_manager:main",
            "task_scheduler = restaurant_butler.task_scheduler:main",
            "waypoint_manager = restaurant_butler.waypoint_manager:main",
        ],
    },
)