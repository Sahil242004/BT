// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

// ============================================================
// Assignment 5:
// Simple HelloWorld Smart Contract
// ============================================================

contract HelloWorld {

    // ========================================================
    // State Variable
    // Stored permanently on blockchain
    // ========================================================

    string public message;

    // ========================================================
    // Constructor
    // Runs only once during deployment
    // ========================================================

    constructor() {

        message = "Hello Blockchain!";
    }

    // ========================================================
    // Function to update message
    // ========================================================

    function setMessage(string memory newMessage) public {

        message = newMessage;
    }

    // ========================================================
    // Function to read message
    // ========================================================

    function getMessage() public view returns(string memory) {

        return message;
    }
}