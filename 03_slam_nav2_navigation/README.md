# Mapping and navigation

The TurtleBot3 maps a world it has never seen, then drives to any point I click on that map.

**[Demo video](navigation_demo.mp4.mp4)** (23 MB, GitHub won't preview it, so use "View raw" to download)

I wrote no code for this one. It is all existing packages, launched in the right order. The work was in understanding what each one does and why it has to be there.

## What has to happen

Think about finding your way in a building you don't know. You need a map, you need to know where you are on it, and only then can you plan a way to the door. A robot needs the same three things.

### The map

The robot has a laser that measures how far away things are, all around it. Drive it around, join all those measurements, and you get a map.

The annoying part is that you need your position to draw the map, and you need the map to find your position. SLAM (Simultaneous Localization and Mapping) works out both together. I used Cartographer for it.

My map came out as 208 x 208 pixels at 5 cm per pixel, so roughly a 10 m square.

### Driving on it

Nav2 does this part. These are the pieces I had to understand:

- AMCL guesses where the robot is by checking which spot on the map matches what the laser sees right now.
- Costmaps mark where it is safe to drive. The global one covers the whole map. The local one is just the area around the robot and keeps updating, so it can catch things that aren't on the map.
- The planner picks the route, using a search like Dijkstra or A*.
- The controller follows that route, which in the end means sending speeds to `/cmd_vel`, the same topic I used by hand in the [move service](../02_turtlebot3_move_service).

## Running it

I used ROS 2 Foxy. Every terminal needs these two lines, so I put them in `.bashrc`:

```bash
source /opt/ros/foxy/setup.bash
export TURTLEBOT3_MODEL=burger
```

**Make the map**, one terminal each:

```bash
# the simulated world
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

# SLAM, this also opens RViz
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True

# drive around until the map has no big gaps
ros2 run turtlebot3_teleop teleop_keyboard

# save it
ros2 run nav2_map_server map_saver_cli -f ~/map
```

Saving gives two files in the home folder: `map.pgm` is the picture, and `map.yaml` has the scale and origin.

**Navigate.** Close Cartographer and the keyboard node, keep Gazebo open, then:

```bash
ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True map:=$HOME/map.yaml
```

In RViz, click **2D Pose Estimate** and show it where the robot is and which way it faces. Then click **Navigation2 Goal** and pick a spot. The robot goes there on its own.

## Don't skip use_sim_time

My VM is slow, so time in the simulator runs slower than real time. If some nodes follow the real clock and others follow the simulator, they stop agreeing on when things happened, go out of sync and throw errors. `use_sim_time:=True` puts them all on the simulator's clock.
