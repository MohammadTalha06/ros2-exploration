# Turtle distance

A node that tells you how far the turtlesim turtle is from the corner of its window.

![Turtlesim with the distance printing in the terminals](media/turtlesim.png)

Top right is the output of `/turtle1/distance_from_origin`. The yellow text on the left is me driving the turtle into the wall. The window ends at about 11.1, so it complains and holds the turtle there.

## How it works

Turtlesim keeps publishing the turtle's position on `/turtle1/pose`. My node subscribes to that, takes x and y, and publishes one number back out:

```
/turtle1/pose  ->  distance_node  ->  /turtle1/distance_from_origin
```

The number is just Pythagoras. (0, 0) is the bottom left corner, x is how far right the turtle is, y is how far up, so the straight line between them is `sqrt(x^2 + y^2)`.

There is no loop in the code asking "where is the turtle now?". ROS 2 calls `calculate_distance` every time a new position comes in, and the node does nothing in between.

The code is in [distance_publisher.py](distance_calculator/distance_publisher.py).

## Running it

Build it first (from your workspace, with this repo inside `src`):

```bash
colcon build --packages-select distance_calculator
source install/setup.bash
```

Then one command per terminal:

```bash
ros2 run turtlesim turtlesim_node
ros2 run distance_calculator distance_publisher
ros2 run turtlesim turtle_teleop_key
ros2 topic echo /turtle1/distance_from_origin
```

Click on the `turtle_teleop_key` terminal before using the arrow keys, otherwise the turtle won't move.

If `ros2 run` can't find the package, that terminal probably hasn't sourced `install/setup.bash`.
