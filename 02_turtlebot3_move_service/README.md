# 2. Move forward for N seconds

This project drives a simulated TurtleBot3. You give it a number of seconds, and it moves forward for that long and then stops.

## The idea

A topic is like a radio: someone keeps talking and anyone can listen. That suits data that never stops, like position.

Here we want something different: ask once, have the job done, and get told when it is finished. ROS 2 calls that a **service**. It works like a phone call.

- The **client** makes the request: "move for 5 seconds".
- The **server** does the work and replies.

~~~text
client  --(5 seconds)-->  server  --(speed)-->  /cmd_vel  -->  robot
client  <----(done)-----  server
~~~

Wheels do not understand "move for 5 seconds". They only understand speed. So the server breaks the job into three steps:

1. Set the forward speed to 1 m/s.
2. Wait for the requested time.
3. Set the speed to 0.

Step 3 matters. Without it, nothing tells the robot to stop.

## Run it

You need the TurtleBot3 simulation packages installed. Copy this folder into the src folder of your ROS 2 workspace, then:

~~~bash
cd ~/ros2_ws
colcon build --packages-select turtlebot3_move_service
source install/setup.bash
~~~

Use three terminals. Load ROS 2 in each one first, and run the source line above in Terminals 2 and 3.

~~~bash
# Terminal 1: open the simulated world
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

# Terminal 2: start the server and leave it running
ros2 run turtlebot3_move_service server

# Terminal 3: move forward for 5 seconds
ros2 run turtlebot3_move_service client 5
~~~

## Good to know

- The request uses AddTwoInts, a ready-made ROS 2 example type. The first number carries the seconds and the second is not used.
- The server handles one request at a time, because it waits while the robot moves.
- This is for simulation. A real TurtleBot3 Burger has a top speed of about 0.22 m/s, so 1 m/s is too fast for it.
- It does not look for obstacles. Leave enough space in front of the robot.

## Demo

> **Video goes here:** the robot moving after the client command is run.

<!-- After uploading media/move_demo.mp4, delete the line above and uncomment this:
[Watch the demo video](media/move_demo.mp4)
-->
