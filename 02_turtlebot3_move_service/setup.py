from setuptools import setup

package_name = 'turtlebot3_move_service'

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
    description='Service that drives a TurtleBot3 forward for a given number of seconds',
    license='TODO: License declaration',
    entry_points={
        'console_scripts': [
            'server = turtlebot3_move_service.server:main',
            'client = turtlebot3_move_service.client:main',
        ],
    },
)
