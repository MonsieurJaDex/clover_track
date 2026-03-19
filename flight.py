import rospy
from clover import srv
from std_srvs.srv import Trigger

from controls import *

rospy.init_node('flight')

get_telemetry = rospy.ServiceProxy('get_telemetry', srv.GetTelemetry)
navigate = rospy.ServiceProxy('navigate', srv.Navigate)
land = rospy.ServiceProxy('land', Trigger)

HEIGHT = 0.3

lift_off(height=0.4, error=0.05)
navigate_wait(x=3, y=1, z=0)
navigate_wait(x=0, y=1, z=0)
navigate_wait(x=1, y=0.8, z=0)
navigate_wait(x=1, y=-1, z=0)
navigate_wait(x=-2, y=-1, z=0, speed=0.5, error=0.1)
navigate_wait(x=-0, y=0, z=1.1, speed=1, error=0.05)
navigate_wait(x=-1, y=1, z=0, speed=0.3, error=0.15)


land()