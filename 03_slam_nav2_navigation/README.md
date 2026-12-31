# 3. Map a place, then drive through it alone

Here the simulated TurtleBot3 first builds a map of its world. Then I pick a point on that map and the robot drives there by itself.

I did not write custom code for this one. I used existing ROS 2 packages and learned how the parts work together.

## The idea

To get anywhere on its own, a robot has to answer three questions:

1. **What does this place look like?** That needs a map.
2. **Where am I on the map?** That is called localization.
3. **How do I get there without hitting anything?** That is path planning.

### Making the map

The robot has a laser scanner that measures the distance to things around it. As it moves, those measurements are joined into one map.

There is a catch. To draw the map, the robot must know where it is. To know where it is, it needs a map. Solving both together is called **SLAM** (Simultaneous Localization and Mapping). I used **Cartographer** for this.

### Driving by itself

**Nav2** handles the second half. Its main parts are:

- **AMCL** estimates where the robot is by comparing the laser readings with the map.
- **The global costmap** covers the whole map and marks which areas are safe or risky.
- **The local costmap** covers the area close to the robot and updates as it moves.
- **The planner** finds a route to the goal.
- **The controller** turns that route into wheel speeds.

## Run it

I used ROS 2 Foxy. Run these two lines in every terminal, or add them to your .bashrc file so they load automatically:

~~~bash
source /opt/ros/foxy/setup.bash
export TURTLEBOT3_MODEL=burger
~~~

### Part A: make the map

~~~bash
# Terminal 1: open the simulated world
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

# Terminal 2: start mapping (this also opens RViz)
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True

# Terminal 3: drive around with the keyboard until the map looks complete
ros2 run turtlebot3_teleop teleop_keyboard

# Terminal 4: save the map
ros2 run nav2_map_server map_saver_cli -f ~/map
~~~

The last command creates two files. map.pgm is the picture of the map, and map.yaml holds its details, such as the scale.

### Part B: drive on its own

Stop the mapping and keyboard terminals, but keep the simulated world open. Then:

~~~bash
ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True map:=$HOME/map.yaml
~~~

In RViz:

1. Click **2D Pose Estimate** and mark where the robot is now.
2. Click **Navigation2 Goal** and pick where it should go.

## Good to know

- **use_sim_time** tells every program to follow the simulator clock. My virtual machine ran slowly, and without this setting the programs went out of sync and gave errors.
- **ros2 run** starts one node. **ros2 launch** can start many together.

## Demo

> **Map image goes here:** the finished map.

> **Video goes here:** the robot driving to a chosen point.

<!-- After uploading the files to media/, delete the two lines above and uncomment these:
![Finished map](media/map.png)

[Watch the navigation video](media/navigation_demo.mp4)
-->
