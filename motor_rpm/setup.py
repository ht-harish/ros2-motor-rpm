import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'motor_rpm'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share',package_name,'launch'),
        glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ht-harish',
    maintainer_email='harishthirulogasampath@gmail.com',
    description='motor_rpm: This package subscribes to cmd_vel and converts them to motor rp values and simulate the motor response behavior',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'motor_rpm_sim = motor_rpm.motor_rpm_sim:main', 
        ],
    },
)
