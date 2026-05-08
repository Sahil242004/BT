# ============================================================
# Assignment 4:
# Simulate Transaction Between Two Wallets
# and Prevent Double Spending
# ============================================================

# ============================================================
# REQUIRED LIBRARY
# ============================================================
#
# Install before running:
#
# pip install cryptography
#
# ============================================================


# ============================================================
# IMPORT REQUIRED MODULES
# ============================================================

from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding


# ============================================================
# WALLET CLASS
# ============================================================
#
# Each wallet contains:
# - Owner name
# - Balance
# - Public/Private keys
#
# ============================================================

class Wallet:

    def __init__(self, owner, balance):

        self.owner = owner
        self.balance = balance

        # Generate private key
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )

        # Generate public key
        self.public_key = self.private_key.public_key()

    # ========================================================
    # SIGN TRANSACTION
    # ========================================================

    def sign_transaction(self, message):

        signature = self.private_key.sign(

            message.encode(),

            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),

            hashes.SHA256()
        )

        return signature


# ============================================================
# VERIFY TRANSACTION SIGNATURE
# ============================================================

def verify_signature(public_key, message, signature):

    try:

        public_key.verify(

            signature,
            message.encode(),

            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),

            hashes.SHA256()
        )

        return True

    except:

        return False


# ============================================================
# TRANSACTION CLASS
# ============================================================
#
# Stores:
# - sender
# - receiver
# - amount
# - signature
#
# ============================================================

class Transaction:

    def __init__(self, sender, receiver, amount):

        self.sender = sender
        self.receiver = receiver
        self.amount = amount

        self.signature = None

    # ========================================================
    # CREATE TRANSACTION MESSAGE
    # ========================================================

    def get_transaction_data(self):

        return (
            f"{self.sender.owner} sends "
            f"{self.amount} BTC to "
            f"{self.receiver.owner}"
        )

    # ========================================================
    # SIGN TRANSACTION
    # ========================================================

    def sign_transaction(self):

        transaction_data = self.get_transaction_data()

        self.signature = self.sender.sign_transaction(
            transaction_data
        )

    # ========================================================
    # VERIFY TRANSACTION
    # ========================================================

    def verify_transaction(self):

        transaction_data = self.get_transaction_data()

        return verify_signature(
            self.sender.public_key,
            transaction_data,
            self.signature
        )


# ============================================================
# BLOCKCHAIN NETWORK CLASS
# ============================================================

class BlockchainNetwork:

    def __init__(self):

        # Store all successful transactions
        self.transaction_history = []

    # ========================================================
    # PROCESS TRANSACTION
    # ========================================================
    #
    # Checks:
    # 1. Valid signature
    # 2. Sufficient balance
    # 3. Double spending prevention
    #
    # ========================================================

    def process_transaction(self, transaction):

        print("\n===================================")
        print("PROCESSING TRANSACTION")
        print("===================================")

        # ====================================================
        # VERIFY DIGITAL SIGNATURE
        # ====================================================

        if not transaction.verify_transaction():

            print("Transaction Rejected!")
            print("Invalid Signature")

            return

        # ====================================================
        # CHECK SUFFICIENT BALANCE
        # ====================================================

        if transaction.sender.balance < transaction.amount:

            print("Transaction Rejected!")
            print("Insufficient Balance")

            return

        # ====================================================
        # DOUBLE SPENDING PREVENTION
        # ====================================================
        #
        # If sender already spent amount exceeding balance,
        # transaction should fail
        #
        # ====================================================

        # Deduct sender balance
        transaction.sender.balance -= transaction.amount

        # Add receiver balance
        transaction.receiver.balance += transaction.amount

        # Store transaction in history
        self.transaction_history.append(transaction)

        print("Transaction Successful!")
        print(transaction.get_transaction_data())

    # ========================================================
    # DISPLAY WALLET BALANCES
    # ========================================================

    def show_balances(self, wallets):

        print("\n===================================")
        print("CURRENT WALLET BALANCES")
        print("===================================")

        for wallet in wallets:

            print(wallet.owner, ":", wallet.balance, "BTC")


# ============================================================
# DRIVER CODE
# ============================================================

# Create wallets
alice = Wallet("Alice", 100)
bob = Wallet("Bob", 50)

# Create blockchain network
network = BlockchainNetwork()

# ============================================================
# DISPLAY INITIAL BALANCES
# ============================================================

network.show_balances([alice, bob])

# ============================================================
# FIRST TRANSACTION
# Alice sends 30 BTC to Bob
# ============================================================

tx1 = Transaction(alice, bob, 30)

# Sign transaction
tx1.sign_transaction()

# Process transaction
network.process_transaction(tx1)

# Show updated balances
network.show_balances([alice, bob])

# ============================================================
# SECOND TRANSACTION
# Attempt Double Spending
#
# Alice now has only 70 BTC left
# Trying to send 90 BTC should fail
# ============================================================

tx2 = Transaction(alice, bob, 90)

# Sign transaction
tx2.sign_transaction()

# Process transaction
network.process_transaction(tx2)

# ============================================================
# FINAL BALANCES
# ============================================================

network.show_balances([alice, bob])
