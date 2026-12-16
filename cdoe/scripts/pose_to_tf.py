#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import math

import rospy
import tf2_ros
from geometry_msgs.msg import TransformStamped
from turtlesim.msg import Pose


class PoseToTF(object):
    def __init__(self):
        self.x0 = None          # 第一帧的位置，作为平移原点
        self.y0 = None
        self.broadcaster = tf2_ros.TransformBroadcaster()
        self.sub = rospy.Subscriber('/turtle1/pose', Pose, self.callback)

    def callback(self, msg):
        # ① 第一帧的 X、Y 作为原点
        if self.x0 is None:
            self.x0, self.y0 = msg.x, msg.y

        t = TransformStamped()
        # ② 当前 ROS 时间戳
        t.header.stamp = rospy.Time.now()
        t.header.frame_id = 'odom'
        t.child_frame_id = 'base_link'

        # ③ 平移：减去第一帧，使起点对应 odom 原点
        t.transform.translation.x = msg.x - self.x0
        t.transform.translation.y = msg.y - self.y0
        t.transform.translation.z = 0.0

        # ④ 偏航角转四元数（只绕 Z 轴旋转）
        t.transform.rotation.x = 0.0
        t.transform.rotation.y = 0.0
        t.transform.rotation.z = math.sin(msg.theta / 2.0)
        t.transform.rotation.w = math.cos(msg.theta / 2.0)

        self.broadcaster.sendTransform(t)


if __name__ == '__main__':
    rospy.init_node('pose_to_tf')
    PoseToTF()
    rospy.spin()
