#ifndef ROBOT_NODES_H
#define ROBOT_NODES_H

#include "behaviortree_cpp/behavior_tree.h"
#include "behaviortree_cpp/bt_factory.h"
#include <iostream>
#include <thread>
#include <chrono>

void simulate_action(const std::string& action_name) {
    std::cout << "[ACTION] " << action_name << std::endl;
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
}

class MoveTowardsDoorOfRoom : public BT::SyncActionNode {
public:
    MoveTowardsDoorOfRoom(const std::string& name)
        : BT::SyncActionNode(name, {}) {}

    BT::NodeStatus tick() override {
        simulate_action("Moving towards the door of the room");
        return BT::NodeStatus::SUCCESS;
    }
};

class IsDoorClosed : public BT::SyncActionNode {
public:
    IsDoorClosed(const std::string& name, const BT::NodeConfig& config)
        : BT::SyncActionNode(name, config) {}

    static BT::PortsList providedPorts() {
        return { BT::InputPort<std::string>("door_type") };
    }

    BT::NodeStatus tick() override {
        auto door_type = getInput<std::string>("door_type");
        if (door_type) {
            std::string blackboard_key = door_type.value() + "_door_closed";
            
            // FIXED: Access blackboard directly instead of using getInput
            auto blackboard = config().blackboard;
            bool is_closed = blackboard->get<bool>(blackboard_key);
            
            std::cout << "[CONDITION] Checking if " << door_type.value() 
                      << " door is closed: " << (is_closed ? "YES" : "NO") << std::endl;
            
            return is_closed ? BT::NodeStatus::SUCCESS : BT::NodeStatus::FAILURE;
        }
        return BT::NodeStatus::FAILURE;
    }
};

class OpenDoor : public BT::SyncActionNode {
public:
    OpenDoor(const std::string& name, const BT::NodeConfig& config)
        : BT::SyncActionNode(name, config) {}

    static BT::PortsList providedPorts() {
        return { BT::InputPort<std::string>("door_type") };
    }

    BT::NodeStatus tick() override {
        auto door_type = getInput<std::string>("door_type");
        if (door_type) {
            simulate_action("Opening the " + door_type.value() + " door");
            
            // FIXED: Update blackboard directly - door is now open
            std::string blackboard_key = door_type.value() + "_door_closed";
            config().blackboard->set(blackboard_key, false);
        }
        return BT::NodeStatus::SUCCESS;
    }
};

class EnterRoom : public BT::SyncActionNode {
public:
    EnterRoom(const std::string& name)
        : BT::SyncActionNode(name, {}) {}

    BT::NodeStatus tick() override {
        simulate_action("Entering the room");
        return BT::NodeStatus::SUCCESS;
    }
};

class MoveTowardsDoorOfFridge : public BT::SyncActionNode {
public:
    MoveTowardsDoorOfFridge(const std::string& name)
        : BT::SyncActionNode(name, {}) {}

    BT::NodeStatus tick() override {
        simulate_action("Moving towards the door of the fridge");
        return BT::NodeStatus::SUCCESS;
    }
};

class FindApple : public BT::SyncActionNode {
public:
    FindApple(const std::string& name)
        : BT::SyncActionNode(name, {}) {}

    BT::NodeStatus tick() override {
        simulate_action("Finding the apple");
        return BT::NodeStatus::SUCCESS;
    }
};

class PickApple : public BT::SyncActionNode {
public:
    PickApple(const std::string& name)
        : BT::SyncActionNode(name, {}) {}

    BT::NodeStatus tick() override {
        simulate_action("Picking the apple");
        return BT::NodeStatus::SUCCESS;
    }
};

class CloseDoorOfFridge : public BT::SyncActionNode {
public:
    CloseDoorOfFridge(const std::string& name, const BT::NodeConfig& config)
        : BT::SyncActionNode(name, config) {}

    static BT::PortsList providedPorts() { return {}; }

    BT::NodeStatus tick() override {
        simulate_action("Closing the door of the fridge");
        
        // Update blackboard - fridge door is now closed again
        config().blackboard->set("fridge_door_closed", true);
        return BT::NodeStatus::SUCCESS;
    }
};

class ExitRoom : public BT::SyncActionNode {
public:
    ExitRoom(const std::string& name)
        : BT::SyncActionNode(name, {}) {}

    BT::NodeStatus tick() override {
        simulate_action("Exiting the room");
        return BT::NodeStatus::SUCCESS;
    }
};

#endif
