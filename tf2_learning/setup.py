from setuptools import find_packages, setup

package_name = 'tf2_learning'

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
    description='TF2 learning package',
    license='TODO',
    entry_points={
        'console_scripts': [
            'tf2_broadcaster = tf2_learning.tf2_broadcaster:main',
        ],
    },
)
