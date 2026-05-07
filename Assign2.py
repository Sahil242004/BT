# ============================================================
# Assignment 2:
# Implement Block Verification Function
# To Validate Blockchain Integrity
# ============================================================

# hashlib:
# Used for SHA-256 hashing
import hashlib

# datetime:
# Used for block timestamps
from datetime import datetime


# ============================================================
# BLOCK CLASS
# ============================================================

class Block:

    def __init__(self, index, timestamp, data, previous_hash):

        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash

        # Generate current block hash
        self.hash = self.calculate_hash()

    # ========================================================
    # Generate SHA-256 hash for block
    # ========================================================

    def calculate_hash(self):

        block_string = (
            str(self.index) +
            str(self.timestamp) +
            str(self.data) +
            str(self.previous_hash)
        )

        return hashlib.sha256(block_string.encode()).hexdigest()


# ============================================================
# BLOCKCHAIN CLASS
# ============================================================

class Blockchain:

    def __init__(self):

        # Initialize blockchain with genesis block
        self.chain = [self.create_genesis_block()]

    # ========================================================
    # Create Genesis Block
    # ========================================================

    def create_genesis_block(self):

        return Block(
            0,
            datetime.now(),
            "Genesis Block",
            "0"
        )

    # ========================================================
    # Get latest block
    # ========================================================

    def get_latest_block(self):

        return self.chain[-1]

    # ========================================================
    # Add block to blockchain
    # ========================================================

    def add_block(self, new_block):

        # Set previous hash
        new_block.previous_hash = self.get_latest_block().hash

        # Recalculate hash
        new_block.hash = new_block.calculate_hash()

        # Add to chain
        self.chain.append(new_block)

    # ========================================================
    # Verify Blockchain Integrity
    # ========================================================
    #
    # Conditions checked:
    #
    # 1. Current block hash must be correct
    # 2. Previous hash must match previous block's hash
    #
    # If any condition fails:
    # Blockchain is considered tampered
    # ========================================================

    def verify_chain(self):

        # Start checking from block 1
        # because block 0 is genesis block
        for i in range(1, len(self.chain)):

            current_block = self.chain[i]
            previous_block = self.chain[i - 1]

            # =================================================
            # Check 1:
            # Is current block hash valid?
            # =================================================

            if current_block.hash != current_block.calculate_hash():

                print("Blockchain Tampered!")
                print("Invalid hash at Block", current_block.index)

                return False

            # =================================================
            # Check 2:
            # Is previous hash correctly linked?
            # =================================================

            if current_block.previous_hash != previous_block.hash:

                print("Blockchain Tampered!")
                print("Broken chain linkage at Block", current_block.index)

                return False

        # If all checks pass
        print("Blockchain Verified Successfully!")
        return True

    # ========================================================
    # Print blockchain
    # ========================================================

    def print_chain(self):

        for block in self.chain:

            print("\n==============================")
            print("Block Index :", block.index)
            print("Timestamp   :", block.timestamp)
            print("Data        :", block.data)
            print("PreviousHash:", block.previous_hash)
            print("Hash        :", block.hash)
            print("==============================")


# ============================================================
# DRIVER CODE
# ============================================================

# Create blockchain
my_blockchain = Blockchain()

# Add blocks
my_blockchain.add_block(
    Block(1, datetime.now(), "Alice pays Bob 10 BTC", "")
)

my_blockchain.add_block(
    Block(2, datetime.now(), "Bob pays Charlie 4 BTC", "")
)

my_blockchain.add_block(
    Block(3, datetime.now(), "Charlie pays David 2 BTC", "")
)

# ============================================================
# Print Original Blockchain
# ============================================================

print("\nORIGINAL BLOCKCHAIN")
my_blockchain.print_chain()

# ============================================================
# Verify Blockchain
# ============================================================

print("\nVERIFYING BLOCKCHAIN...")
my_blockchain.verify_chain()


# ============================================================
# TAMPERING THE BLOCKCHAIN
# ============================================================

print("\nTAMPERING BLOCKCHAIN...")

# Change transaction data illegally
my_blockchain.chain[2].data = "Bob pays Charlie 1000 BTC"

# ============================================================
# Verify Again After Tampering
# ============================================================

print("\nVERIFYING BLOCKCHAIN AFTER TAMPERING...")
my_blockchain.verify_chain()