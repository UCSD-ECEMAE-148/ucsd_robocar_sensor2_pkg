# ucsd_robocar_sensor_pkg 

<div>

## Table of Contents
  - [**Config**](#config)
    - [ld06](#ld06)
    - [livox_lidar_config](#livox_lidar_config)
    - [my_razor](#my_razor)
    - [rp_lidar](#rp_lidar)
    - [sick_tim_5xx](#sick_tim_5xx)
  - [**Nodes**](#nodes)
    - [webcam_node](#webcam_node)
  - [**Topics**](#topics)
    - [scan](#scan)
    - [camera](#camera)
    - [imu](#imu)
    - [gps](#gps)
  - [**Launch**](#launch)
    - [lidar_bpearl](#lidar_bpearl)
    - [lidar_ld06](#lidar_ld06)
    - [lidar_livox](#lidar_livox)
    - [lidar_rp](#lidar_rp)
    - [lidar_sicktim](#lidar_sicktim)
    - [camera_intel455](#camera-navigation-calibration-launch)
    - [imu_artemis](#imu_artemis)

<div align="center">

## Nodes

</div>


### **webcam_node**

Associated file: **webcam_node.py**

Associated Topics:
- Publishes to the [camera](#camera)

This node simply reads from the camera with cv2's interface and publishes the image to the
[camera](#camera) topic. Before publishing, the image is reformatted from the cv image format
so it can be passed through the ROS topic message structure.


<div align="center">

## Topics

</div>

### **scan** 
| Name       | Msg Type              | Info                                                       |
| ---------- | --------------------- | ---------------------------------------------------------- |
| /scan   | sensor_msgs.msg.LaserScan  | Array containing distance data at specific angles        |


#### **camera**
| Name       | Msg Type              | Info                                                       |
| ---------- | --------------------- | ---------------------------------------------------------- |
| /camera/color/image_raw | sensor_msgs.msg.Image | Image last read from USB camera image                      |

#### **imu**
| Name       | Msg Type              | Info                                                       |
| ---------- | --------------------- | ---------------------------------------------------------- |
| /imu    |   |  |


#### **gps**
| Name       | Msg Type              | Info                                                       |
| ---------- | --------------------- | ---------------------------------------------------------- |
|    |   |  |


<div align="center">

## Launch

</div>

#### **lidar_bpearl**

#### **lidar_ld06**

#### **lidar_livox**

#### **lidar_rp**

#### **lidar_sicktim**

#### **camera_intel455**

#### **imu_artemis**

