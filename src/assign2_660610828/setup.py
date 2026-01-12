import os
from glob import glob
from setuptools import setup

package_name = 'assign2_660610828'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],

    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name,
         ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*'))

    ],

    install_requires=['setuptools'],
    zip_safe=True,

    maintainer='tao',
    maintainer_email='tao@tao',
    description='ROS 2 Jazzy assignment package',
    license='Apache-2.0',

    tests_require=['pytest'],

    entry_points={
        'console_scripts': [
            'talker = assign2_660610828.talker:main',
            'listener1 = assign2_660610828.listener1:main',
            'listener2 = assign2_660610828.listener2:main',
        ],
    },
)

