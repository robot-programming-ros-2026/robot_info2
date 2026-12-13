from setuptools import setup

package_name = 'robot_info2'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='nicosaurbier',
    maintainer_email='100551078@alumnos.uc3m.es',
    description='ROS 2 listener of the /keyboard_control topic bridged from ROS 1',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'robot_info2_node = robot_info2.robot_info2_node:main',
        ],
    },
)