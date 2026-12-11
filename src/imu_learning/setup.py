from setuptools import find_packages, setup

package_name = 'imu_learning'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='lahar',
    maintainer_email='lahar@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
                  'imu_publisher = imu_learning.imu_publisher:main',
                   'phyphox_publisher = imu_learning.phyphox_publisher:main',
        ],
    },
)
