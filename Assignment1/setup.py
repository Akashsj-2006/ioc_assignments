from setuptools import setup

package_name = 'ros2_part'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Akash',
    maintainer_email='akash@example.com',
    description='Simple ROS2 node for assignment',
    license='MIT',
    entry_points={
        'console_scripts': [
            'simple_node = ros2_part.simple_node:main',
        ],
    },
)
