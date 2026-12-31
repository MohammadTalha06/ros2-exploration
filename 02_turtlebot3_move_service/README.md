# Move for N seconds

Give it a number, and the simulated TurtleBot3 drives forward for that many seconds and stops.

```bash
ros2 run turtlebot3_move_service client 5
```

## Why a service

In the turtle project the data never stops, so a topic made sense. This is different. I want to ask for one thing, once, and know when it is done. In ROS 2 that is a service: the client asks, the server does the job and answers.

My first version wasn't a service at all. It was one script that read the number and published the speed itself. It could move the robot, but only that script could use it. With a server running, any node can ask for the same move.

## What the server does

A robot doesn't understand "go for 5 seconds". It only takes a speed, on `/cmd_vel`. So the server:

1. publishes 1 m/s
2. sleeps for the number of seconds you gave
3. publishes 0

The zero is the important one. The robot keeps the last speed it was told, so without it nothing says stop.

Before all that there is a `time.sleep(1)`. I added it in the first script: a new publisher needs a moment to connect to whoever is listening, and a message sent before that can simply get lost. I kept it in the server too.

Code: [server.py](turtlebot3_move_service/server.py) and [client.py](turtlebot3_move_service/client.py).

## Running it

You need the TurtleBot3 simulation packages. Build from your workspace, with this repo inside `src`:

```bash
colcon build --packages-select turtlebot3_move_service
source install/setup.bash
```

Terminal 1, the simulated world:

```bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

Terminal 2, the server. Leave it running:

```bash
ros2 run turtlebot3_move_service server
```

Terminal 3, the request:

```bash
ros2 run turtlebot3_move_service client 5
```

## Things I'd change

- The request type is `AddTwoInts`, borrowed from the ROS 2 examples. Seconds go in `a`, and `b` is always 0. A proper custom service type would be cleaner.
- `time.sleep` blocks the server, so you can't cancel a move halfway. An action would fit better for that.
- It doesn't look where it's going. If there is a wall 3 metres ahead and you ask for 5 seconds, it will hit the wall.
- 1 m/s is fine in simulation, but a real Burger tops out at about 0.22 m/s.
