@244924821844149 Asgn 6 ka yeh code update karr:

// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

// ============================================================
// Assignment 6:
// Simple Token Transfer Smart Contract
// ============================================================

contract SimpleToken {

    // ========================================================
    // Token Details
    // ========================================================

    string public tokenName = "MyToken";
    string public tokenSymbol = "MTK";

    // ========================================================
    // Total Supply of Tokens
    // ========================================================

    uint public totalSupply = 1000;

    // ========================================================
    // Mapping:
    // Stores token balance of each account
    // ========================================================

    mapping(address => uint) public balances;

    // ========================================================
    // Constructor
    // Runs once during deployment
    // Assigns all tokens to contract deployer
    // ========================================================

    constructor() {

        balances[msg.sender] = totalSupply;
    }

    // ========================================================
    // Transfer Function
    // Used to transfer tokens between accounts
    // ========================================================

    function transfer(address receiver, uint amount) public {

        // ====================================================
        // Check sufficient balance
        // ====================================================

        require(
            balances[msg.sender] >= amount,
            "Insufficient Balance"
        );

        // ====================================================
        // Deduct tokens from sender
        // ====================================================

        balances[msg.sender] -= amount;

        // ====================================================
        // Add tokens to receiver
        // ====================================================

        balances[receiver] += amount;
    }

    // ========================================================
    // Check Balance Function
    // ========================================================

    function checkBalance(address user)
        public
        view
        returns(uint)
    {

        return balances[user];
    }
}
