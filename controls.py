import rospy
from clover import srv
from std_msgs.msg import String
import math

get_telemetry = rospy.ServiceProxy('get_telemetry', srv.GetTelemetry)
navigate = rospy.ServiceProxy('navigate', srv.Navigate)

pub = rospy.Publisher("/MovPos", String, queue_size=10)

# point-to-point time duration
def p2p_time_await(speed: float, error: float) -> None:
    while not rospy.is_shutdown():
        telemetry = get_telemetry(frame_id="navigate_target")
        if math.sqrt(telemetry.x ** 2 + telemetry.y ** 2 + telemetry.z ** 2) <= error:
            break
        speed = max(speed, 0.1)
        t = min(0.1 / speed, 0.1)
        rospy.sleep(t)

# lift off method
def lift_off(height: float, speed: float = 1.0, error: float = 0.1) -> None:
    pub.publish("Liftoff: {}m".format(height))

    navigate(x=0, y=0, z=height, speed=speed, frame_id="body", auto_arm=True)
    rospy.sleep(0.1)
    p2p_time_await(speed, error)

# safe movement method
def navigate_wait(x: int, y: int, z: int, speed: float = 1.5, frame_id: str = "body", auto_arm: bool = False, error: float = 0.08) -> None:
    telemetry = get_telemetry(frame_id="navigate_target")
    pub.publish("({}, {}, {}) -> ({}, {}, {}) [{} m/s]".format(x, y, z, telemetry.x, telemetry.y, telemetry.z, speed))

    navigate(x=x, y=y, z=z, frame_id=frame_id, auto_arm=auto_arm, speed=speed)
    rospy.sleep(0.1)
    p2p_time_await(speed, error)