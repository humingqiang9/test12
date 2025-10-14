// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract RandomContract_8927 {
    address payable public owner;

    constructor() {
        owner = payable(msg.sender);
    }

    function withdraw() external {
        require(msg.sender == owner, "Only the owner can withdraw");
        owner.transfer(address(this).balance);
    }

    // A payable function to receive Ether
    function deposit() external payable {
        // Function body can be empty to just receive funds
        // Or add logic here if needed
    }

    // Function to check the balance of the contract
    function getBalance() external view returns (uint256) {
        return address(this).balance;
    }
}