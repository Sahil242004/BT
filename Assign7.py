# ============================================================
# Assignment 7:
# Analyze Bitcoin Block Structure
# and Compute Merkle Root
# ============================================================

# hashlib:
# Used for SHA-256 hashing
import hashlib


# ============================================================
# FUNCTION TO GENERATE SHA-256 HASH
# ============================================================

def sha256(data):

    return hashlib.sha256(data.encode()).hexdigest()


# ============================================================
# FUNCTION TO COMPUTE MERKLE ROOT
# ============================================================
#
# Merkle Tree:
# - Combines transaction hashes pairwise
# - Continues hashing until one hash remains
# - Final hash = Merkle Root
#
# ============================================================

def compute_merkle_root(transactions):

    # ========================================================
    # STEP 1:
    # Hash all transactions individually
    # ========================================================

    transaction_hashes = []

    for tx in transactions:

        tx_hash = sha256(tx)

        transaction_hashes.append(tx_hash)

    print("\n===================================")
    print("INITIAL TRANSACTION HASHES")
    print("===================================")

    for h in transaction_hashes:

        print(h)

    # ========================================================
    # STEP 2:
    # Continue until only one hash remains
    # ========================================================

    while len(transaction_hashes) > 1:

        new_level = []

        print("\n===================================")
        print("NEXT MERKLE TREE LEVEL")
        print("===================================")

        # ====================================================
        # Process hashes in pairs
        # ====================================================

        for i in range(0, len(transaction_hashes), 2):

            left = transaction_hashes[i]

            # =================================================
            # If odd number of hashes:
            # duplicate last hash
            # =================================================

            if i + 1 < len(transaction_hashes):

                right = transaction_hashes[i + 1]

            else:

                right = left

            # =================================================
            # Combine two hashes and hash again
            # =================================================

            combined = left + right

            combined_hash = sha256(combined)

            new_level.append(combined_hash)

            print("Left Hash :", left)
            print("Right Hash:", right)
            print("Combined  :", combined_hash)
            print()

        # Move to next level
        transaction_hashes = new_level

    # ========================================================
    # Final remaining hash = Merkle Root
    # ========================================================

    return transaction_hashes[0]


# ============================================================
# SAMPLE BITCOIN TRANSACTIONS
# ============================================================

transactions = [

    "Alice pays Bob 2 BTC",
    "Bob pays Charlie 1 BTC",
    "Charlie pays David 0.5 BTC",
    "David pays Emma 0.2 BTC"
]


# ============================================================
# BITCOIN BLOCK STRUCTURE
# ============================================================
#
# A Bitcoin block contains:
# - Block Version
# - Previous Block Hash
# - Merkle Root
# - Timestamp
# - Difficulty Target
# - Nonce
#
# ============================================================

bitcoin_block = {

    "Version": "1.0",

    "Previous_Block_Hash":
    "000000000000000000abc123xyz456",

    "Timestamp":
    "2026-05-07 12:00:00",

    "Difficulty_Target":
    "0000FFFFFFFFFFFFFFFFFFFFFFFF",

    "Nonce":
    2083236893
}


# ============================================================
# COMPUTE MERKLE ROOT
# ============================================================

merkle_root = compute_merkle_root(transactions)

# Add Merkle Root into block
bitcoin_block["Merkle_Root"] = merkle_root


# ============================================================
# DISPLAY BITCOIN BLOCK
# ============================================================

print("\n===================================")
print("BITCOIN BLOCK STRUCTURE")
print("===================================")

for key, value in bitcoin_block.items():

    print(f"{key} : {value}")


# ============================================================
# DISPLAY FINAL MERKLE ROOT
# ============================================================

print("\n===================================")
print("FINAL MERKLE ROOT")
print("===================================")

print(merkle_root)