# ============================================================
# Assignment 3:
# Generate Public/Private Key Pair
# and Simulate a Digital Wallet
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

# RSA key generation
from cryptography.hazmat.primitives.asymmetric import rsa

# Convert keys into readable formats
from cryptography.hazmat.primitives import serialization

# Hashing algorithm for signatures
from cryptography.hazmat.primitives import hashes

# Used for digital signatures
from cryptography.hazmat.primitives.asymmetric import padding


# ============================================================
# WALLET CLASS
# ============================================================
#
# Each wallet contains:
# 1. Private Key
# 2. Public Key
#
# Private Key:
# - Secret key
# - Used to sign transactions
#
# Public Key:
# - Shared with others
# - Used to verify signatures
#
# ============================================================

class Wallet:

    # Constructor
    def __init__(self):

        # ====================================================
        # GENERATE PRIVATE KEY
        # ====================================================

        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )

        # ====================================================
        # GENERATE PUBLIC KEY
        # ====================================================

        self.public_key = self.private_key.public_key()

    # ========================================================
    # DISPLAY KEYS
    # ========================================================

    def display_keys(self):

        # Convert private key into readable PEM format
        private_pem = self.private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption()
        )

        # Convert public key into readable PEM format
        public_pem = self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

        print("\n================ PRIVATE KEY ================\n")
        print(private_pem.decode())

        print("\n================ PUBLIC KEY ================\n")
        print(public_pem.decode())

    # ========================================================
    # SIGN MESSAGE
    # ========================================================
    #
    # Private key is used to sign a message
    #
    # ========================================================

    def sign_message(self, message):

        signature = self.private_key.sign(

            # Convert message into bytes
            message.encode(),

            # Padding scheme
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),

            # Hashing algorithm
            hashes.SHA256()
        )

        return signature


# ============================================================
# FUNCTION TO VERIFY DIGITAL SIGNATURE
# ============================================================
#
# Public key verifies:
# - message authenticity
# - sender identity
#
# ============================================================

def verify_signature(public_key, message, signature):

    try:

        # Verify signature
        public_key.verify(
            signature,
            message.encode(),

            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),

            hashes.SHA256()
        )

        print("\nSignature Verified Successfully!")
        return True

    except:

        print("\nInvalid Signature!")
        return False


# ============================================================
# DRIVER CODE
# ============================================================

# Create wallet
user_wallet = Wallet()

# ============================================================
# DISPLAY GENERATED KEYS
# ============================================================

user_wallet.display_keys()

# ============================================================
# CREATE A SAMPLE MESSAGE
# ============================================================

message = "Alice pays Bob 5 BTC"

print("\nOriginal Message:")
print(message)

# ============================================================
# SIGN THE MESSAGE
# ============================================================

signature = user_wallet.sign_message(message)

print("\nDigital Signature Generated!")

# Print signature in hexadecimal form
print(signature.hex())


# ============================================================
# VERIFY THE SIGNATURE
# ============================================================

verify_signature(
    user_wallet.public_key,
    message,
    signature
)

# ============================================================
# TAMPERED MESSAGE TEST
# ============================================================

fake_message = "Alice pays Bob 500 BTC"

print("\nTrying to verify fake message...")

verify_signature(
    user_wallet.public_key,
    fake_message,
    signature
)