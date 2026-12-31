# 1. How far is the turtle?

Turtlesim is a small 2D simulator that comes with ROS 2. It shows a turtle in a window and keeps announcing where that turtle is.

This node listens to the position, works out how far the turtle is from the corner (0, 0), and announces that distance for anyone else to use.

## The idea

A robot is many small programs that need to share information. In ROS 2, each program is a **node**, and nodes share information over named channels called **topics**.

- A **subscriber** listens to a topic.
- A **publisher** talks on a topic.

This node does both:

~~~text
/turtle1/pose  -->  distance_node  -->  /turtle1/distance_from_origin
  (x, y)            does the maths        one number
~~~

The maths is Pythagoras. If the turtle is x steps across and y steps up, the straight-line distance is:

~~~text
distance = sqrt(x^2 + y^2)
~~~

The node never asks for the position. Each time a new one arrives, ROS 2 calls the calculate_distance function.

## Run it

Copy this folder into the src folder of your ROS 2 workspace, then:

~~~bash
cd ~/ros2_ws
colcon build --packages-select distance_calculator
source install/setup.bash
~~~

Use four terminals. Load ROS 2 in each one first, and run the source line above in Terminal 2.

~~~bash
# Terminal 1: open the turtle window
ros2 run turtlesim turtlesim_node

# Terminal 2: start this node
ros2 run distance_calculator distance_publisher

# Terminal 3: drive the turtle with the arrow keys
ros2 run turtlesim turtle_teleop_key

# Terminal 4: watch the distance change
ros2 topic echo /turtle1/distance_from_origin
~~~

## Demo

> **Image goes here:** the turtle window next to the terminal printing distances.

<!-- After uploading media/turtlesim_demo.png, delete the line above and uncomment this:
![Turtlesim with live distance output](media/turtlesim_demo.png)
-->
