from setuptools import setup

package_name = 'distance_calculator'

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
    maintainer='talha06',
    maintainer_email='talha06@todo.todo',
    description='Publishes the turtlesim turtle distance from the origin',
    license='TODO: License declaration',
    entry_points={
        'console_scripts': [
            'distance_publisher = distance_calculator.distance_publisher:main',
        ],
    },
)
