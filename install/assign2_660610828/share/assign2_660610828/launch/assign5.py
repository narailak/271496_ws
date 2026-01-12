import launch
import launch_ros.actions


def generate_launch_description():
    return launch.LaunchDescription([
        launch_ros.actions.Node(
            package='assign2_660610828',
            executable='talker',
            name='talker',
            arguments=['--ros-args','-r','/gossip_660610828:=assignment5',
                                        '-p','who:=myROS',
                                        '-p','speaking:=say',
                                        '-p','spk_msg:=y so EZ']),
        launch_ros.actions.Node(
            package='assign2_660610828',
            executable='listener1',
            name='listener1',
            ros_arguments=['--ros-args','-r','/gossip_660610828:=assignment5']),
            
        launch_ros.actions.Node(
            package='assign2_660610828',
            executable='listener2',
            name='listener2',
            ros_arguments=['--ros-args','-r','/gossip_660610828:=assignment5']),
    ])
