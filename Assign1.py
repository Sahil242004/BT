# ============================================================
# Assignment 1:
# Create a Simple Blockchain in Python
# Using Hashing and Linked Blocks
# ============================================================

# hashlib:
# Used to generate SHA-256 hashes for blocks
import hashlib

# datetime:
# Used to store the timestamp of each block
from datetime import datetime


# ============================================================
# BLOCK CLASS
# Each block stores:
# 1. Index (position in chain)
# 2. Timestamp
# 3. Data
# 4. Previous block hash
# 5. Current block hash
# ============================================================

class Block:

    # Constructor to initialize block values
    def __init__(self, index, timestamp, data, previous_hash):

        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash

        # Generate hash for current block
        self.hash = self.calculate_hash()

    # ========================================================
    # Function to calculate hash of the block
    # SHA-256 hashing algorithm is used
    # ========================================================

    def calculate_hash(self):

        # Combine all block information into one string
        block_string = (
            str(self.index) +
            str(self.timestamp) +
            str(self.data) +
            str(self.previous_hash)
        )

        # Encode string and generate SHA-256 hash
        return hashlib.sha256(block_string.encode()).hexdigest()


# ============================================================
# BLOCKCHAIN CLASS
# Manages the complete blockchain
# ============================================================

class Blockchain:

    # Constructor
    def __init__(self):

        # Create blockchain list
        self.chain = [self.create_genesis_block()]

    # ========================================================
    # Genesis Block:
    # First block of blockchain
    # Previous hash is set to "0"
    # ========================================================

    def create_genesis_block(self):

        return Block(
            0,
            datetime.now(),
            "Genesis Block",
            "0"
        )

    # ========================================================
    # Get latest block from chain
    # ========================================================

    def get_latest_block(self):

        return self.chain[-1]

    # ========================================================
    # Add new block to blockchain
    # ========================================================

    def add_block(self, new_block):

        # Link previous hash
        new_block.previous_hash = self.get_latest_block().hash

        # Recalculate hash after updating previous hash
        new_block.hash = new_block.calculate_hash()

        # Add block to chain
        self.chain.append(new_block)

    # ========================================================
    # Display blockchain
    # ========================================================

    def print_chain(self):

        for block in self.chain:

            print("\n==============================")
            print("Block Index:", block.index)
            print("Timestamp  :", block.timestamp)
            print("Data       :", block.data)
            print("Prev Hash  :", block.previous_hash)
            print("Hash       :", block.hash)
            print("==============================")



# ============================================================
# DRIVER CODE
# ============================================================

# Create blockchain object
my_blockchain = Blockchain()

# Add new blocks
my_blockchain.add_block(
    Block(1, datetime.now(), "Alice pays Bob 5 BTC", "")
)

my_blockchain.add_block(
    Block(2, datetime.now(), "Bob pays Charlie 2 BTC", "")
)

my_blockchain.add_block(
    Block(3, datetime.now(), "Charlie pays David 1 BTC", "")
)

# Print complete blockchain
my_blockchain.print_chain()