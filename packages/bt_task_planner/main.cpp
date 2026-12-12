#include "behaviortree_cpp/bt_factory.h"
#include "robot_nodes.h"
#include <iostream>

void runTest(BT::BehaviorTreeFactory& factory, 
             const std::string& test_name,
             bool room_door_open = false, 
             bool fridge_door_open = false) {
    
    std::cout << "\n========================================" << std::endl;
    std::cout << "TEST: " << test_name << std::endl;
    std::cout << "========================================" << std::endl;
    std::cout << "Initial State:" << std::endl;
    std::cout << "  - Room door: " << (room_door_open ? "OPEN" : "CLOSED") << std::endl;
    std::cout << "  - Fridge door: " << (fridge_door_open ? "OPEN" : "CLOSED") << std::endl;
    std::cout << "========================================\n" << std::endl;

    // Create tree with custom blackboard
    auto blackboard = BT::Blackboard::create();
    blackboard->set("room_door_closed", !room_door_open);
    blackboard->set("fridge_door_closed", !fridge_door_open);
    
    auto tree = factory.createTreeFromFile("./tree.xml", blackboard);
    
    // Execute the tree
    BT::NodeStatus status = tree.tickWhileRunning();

    std::cout << "\n========================================" << std::endl;
    if (status == BT::NodeStatus::SUCCESS) {
        std::cout << "Task completed successfully!" << std::endl;
    } else {
        std::cout << "Task failed!" << std::endl;
    }
    std::cout << "========================================\n" << std::endl;
}

int main() {
    // Create the BehaviorTreeFactory
    BT::BehaviorTreeFactory factory;

    // Register all custom nodes
    factory.registerNodeType<MoveTowardsDoorOfRoom>("MoveTowardsDoorOfRoom");
    factory.registerNodeType<IsDoorClosed>("IsDoorClosed");
    factory.registerNodeType<OpenDoor>("OpenDoor");
    factory.registerNodeType<EnterRoom>("EnterRoom");
    factory.registerNodeType<MoveTowardsDoorOfFridge>("MoveTowardsDoorOfFridge");
    factory.registerNodeType<FindApple>("FindApple");
    factory.registerNodeType<PickApple>("PickApple");
    factory.registerNodeType<CloseDoorOfFridge>("CloseDoorOfFridge");
    factory.registerNodeType<ExitRoom>("ExitRoom");

    // Test 1: Both doors closed (original scenario)
    runTest(factory, "Both doors closed", false, false);
    
    // Test 2: Room door already open
    runTest(factory, "Room door already open", true, false);
    
    // Test 3: Both doors already open
    runTest(factory, "Both doors already open", true, true);
    
    // Test 4: Only fridge door open
    runTest(factory, "Only fridge door open", false, true);

    return 0;
}
