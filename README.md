# ROS 2 Exploration

Three small ROS 2 projects I did for my robotics club in February and March 2026. The first one only measures how far a turtle has walked from a corner. By the third, I click a point on a map and the robot drives there by itself.

![Turtlesim running with my distance node](01_turtlesim_distance/media/turtlesim.png)

Everything here runs in simulation. No real robot was involved (or harmed, though the turtle did hit the wall a lot).

## The projects

### [1. Turtle distance](01_turtlesim_distance)

Turtlesim announces where its turtle is, many times a second. I wrote a node that listens, works out the distance from the corner, and publishes that number for anyone who wants it. It's about 40 lines of Python, but listening to one thing and publishing another is what most ROS nodes do.

### [2. Move for N seconds](02_turtlebot3_move_service)

Type `client 5` and a TurtleBot3 drives forward for 5 seconds, then stops. My first version was a single script. I then rewrote it as a server and a client, so that any node can ask for the move.

### [3. Mapping and navigation](03_slam_nav2_navigation)

I drive the robot around once so it can build a map with its laser. After that I click a point and it finds its own way there. I didn't write code for this one. It uses Cartographer and Nav2, and my notes explain what each part is doing. There's a [demo video](03_slam_nav2_navigation/navigation_demo.mp4.mp4) too.

## ROS 2, the short version

A robot has a lot going on at once: reading the laser, working out where it is, choosing a path, turning the wheels. You could put all of that in one big program, but then one crash takes everything down and you can't swap any part out.

So ROS 2 splits it into small programs called nodes and gives them ways to talk:

- **Topic:** a node keeps publishing and whoever cares can listen. Good for things that never stop, like position. Project 1 is this.
- **Service:** ask once, get one answer. Project 2 is this.

The nodes don't know about each other, only about the topic or service name. In project 2 I send speeds to `/cmd_vel` myself. In project 3, Nav2 sends them to the same topic. The robot can't tell the difference.

## Things to watch out for

**A message can be sent too early.** If you create a publisher and use it on the very next line, nobody may be connected yet and the message is lost. That's why there is a one second wait before the robot gets its first speed in project 2.

**Robots don't stop by themselves.** You set a speed, and it stays set until you send zero.

**Two clocks are worse than one slow clock.** Gazebo ran slowly in my VM. Without `use_sim_time:=True` the nodes went out of sync and threw errors.

**Package names have to match everywhere.** My original `setup.py` for project 1 called the package `distance_calculator` in one place and `turtle_distance` in another. It's fixed here.

## Trying it yourself

I used ROS 2 Foxy with TurtleBot3 and Gazebo. Foxy no longer gets updates, so on a new setup you'd probably pick a newer version. I haven't tested these on one.

```bash
cd ~/ros2_ws/src
git clone https://github.com/MohammadTalha06/ros2-exploration.git
cd ..
colcon build
source install/setup.bash
```

That builds projects 1 and 2. Project 3 has nothing to build, only commands to run. Each folder's README has the exact steps, and project 1 is the easiest to start with because it only needs turtlesim.
