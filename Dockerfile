
FROM ros:lyrical-ros-base

SHELL ["/bin/bash", "-c"]

RUN apt-get update && apt-get install -y \
    python3-colcon-common-extensions \
    python3-pip \
    nano \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /ros2_ws

COPY src/ /ros2_ws/src/

CMD ["bash"]
