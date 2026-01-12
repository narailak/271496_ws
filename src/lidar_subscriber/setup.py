from setuptools import setup
import os
from glob import glob

package_name = 'lidar_subscriber'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='tao',
    maintainer_email='tao@todo.todo',
    description='Lidar subscriber package',
    license='TODO',
    entry_points={
        'console_scripts': [
            'scan_sub = lidar_subscriber.scan_sub:main',
        ],
    },
)

