# ============================================================
# Assignment 8:
# Implement a Simple Proof-of-Work Mechanism
# for Mining Blocks
# ============================================================

# hashlib:
# Used for SHA-256 hashing
import hashlib

# time:
# Used to measure mining time
import time


# ============================================================
# BLOCK CLASS
# ============================================================

class Block:

    # Constructor
    def __init__(self, data, previous_hash):

        self.data = data
        self.previous_hash = previous_hash

        # Nonce:
        # Number adjusted during mining
        self.nonce = 0

        # Initial hash
        self.hash = self.calculate_hash()

    # ========================================================
    # FUNCTION TO CALCULATE BLOCK HASH
    # ========================================================

    def calculate_hash(self):

        block_data = (
            str(self.data) +
            str(self.previous_hash) +
            str(self.nonce)
        )

        return hashlib.sha256(block_data.encode()).hexdigest()

    # ========================================================
    # PROOF-OF-WORK MINING FUNCTION
    # ========================================================
    #
    # Goal:
    # Find a hash beginning with specific number of zeros
    #
    # Example difficulty = 4
    # Valid hash:
    # 0000ab34c9....
    #
    # ========================================================

    def mine_block(self, difficulty):

        print("\n===================================")
        print("MINING BLOCK...")
        print("Difficulty Level:", difficulty)
        print("===================================")

        # Create target pattern
        target = "0" * difficulty

        start_time = time.time()

        # ====================================================
        # Continue changing nonce until valid hash found
        # ====================================================

        while self.hash[:difficulty] != target:

            # Increase nonce
            self.nonce += 1

            # Generate new hash
            self.hash = self.calculate_hash()

        end_time = time.time()

        # ====================================================
        # Mining Successful
        # ====================================================

        print("\nBLOCK MINED SUCCESSFULLY!")
        print("Nonce Found :", self.nonce)
        print("Block Hash  :", self.hash)

        print(
            "Mining Time :",
            round(end_time - start_time, 4),
            "seconds"
        )


# ============================================================
# SIMPLE BLOCKCHAIN CLASS
# ============================================================

class Blockchain:

    def __init__(self, difficulty):

        self.chain = []

        self.difficulty = difficulty

        # Create Genesis Block
        genesis_block = Block(
            "Genesis Block",
            "0"
        )

        genesis_block.mine_block(self.difficulty)

        self.chain.append(genesis_block)

    # ========================================================
    # GET LATEST BLOCK
    # ========================================================

    def get_latest_block(self):

        return self.chain[-1]

    # ========================================================
    # ADD NEW BLOCK
    # ========================================================

    def add_block(self, new_block):

        # Link previous hash
        new_block.previous_hash = self.get_latest_block().hash

        # Mine the block
        new_block.mine_block(self.difficulty)

        # Add block to chain
        self.chain.append(new_block)

    # ========================================================
    # DISPLAY BLOCKCHAIN
    # ========================================================

    def print_chain(self):

        print("\n===================================")
        print("BLOCKCHAIN DATA")
        print("===================================")

        for i, block in enumerate(self.chain):

            print("\nBlock Number :", i)
            print("Data          :", block.data)
            print("Previous Hash :", block.previous_hash)
            print("Nonce         :", block.nonce)
            print("Hash          :", block.hash)


# ============================================================
# DRIVER CODE
# ============================================================

# ============================================================
# Difficulty Level
#
# Higher difficulty:
# - More leading zeros required
# - More mining time needed
# ============================================================

difficulty = 4

# Create blockchain
my_blockchain = Blockchain(difficulty)

# ============================================================
# ADD BLOCKS
# ============================================================

block1 = Block(
    "Alice pays Bob 5 BTC",
    ""
)

my_blockchain.add_block(block1)

block2 = Block(
    "Bob pays Charlie 2 BTC",
    ""
)

my_blockchain.add_block(block2)

block3 = Block(
    "Charlie pays David 1 BTC",
    ""
)

my_blockchain.add_block(block3)

# ============================================================
# DISPLAY COMPLETE BLOCKCHAIN
# ============================================================

my_blockchain.print_chain()