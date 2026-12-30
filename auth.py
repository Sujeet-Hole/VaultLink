import time
import json
import base64
import hashlib
import hmac

# Algorithm label (note: not actually used below — HMAC-SHA256 is hardcoded)
algorithm = "HS2565"   # ⚠️ typo, should be "HS256"

# Shared secret used to sign/verify tokens.
# ⚠️ In production, never hardcode this — load from env var / secrets manager.
secret_key = "sujeet_is_the_discipline_person"


def create_token(user_id):
    """
    Create a signed token for a user.

    Token format:  <base64_payload>.<hex_signature>
    Payload:       {"user_id": <id>, "exp": <unix_time + 1 hour>}
    Signature:     HMAC-SHA256(secret_key, payload_string)
    """

    # 1. Build payload: user id + expiry timestamp (now + 3600 seconds = 1 hour)
    payload = json.dumps({"user_id": user_id, "exp": time.time() + 3600})

    # 2. Base64-url-encode the payload so it can travel safely in a URL
    encoded_payload = base64.urlsafe_b64encode(payload.encode()).decode()

    # 3. Build the string that will be signed: "<encoded_payload>.<secret_key>"
    string_to_sign = (encoded_payload + "." + secret_key).encode()

    # 4. Sign it with HMAC-SHA256 and hex-encode the result
    signature = hmac.new(
        secret_key.encode(),
        string_to_sign,
        digestmod=hashlib.sha256
    ).hexdigest()

    # 5. Return "<encoded_payload>.<signature>"
    return encoded_payload + "." + signature


def verify_token(token):
    """
    Verify a token produced by create_token().

    Returns:
        user_id  -> if token is valid and not expired
        False    -> if token is malformed, tampered, or expired
    """

    # 1. Split token into parts: [encoded_payload, signature]
    parts = token.split(".")

    # Token must have exactly 2 parts; anything else is invalid
    if len(parts) != 2:
        return False

    payload = parts[0]
    signature = parts[1]

    # 2. Recompute the signature from the received payload
    #    (same steps as in create_token)
    string_to_sign = (payload + "." + secret_key).encode()
    new_signature = hmac.new(
        secret_key.encode(),
        string_to_sign,
        digestmod=hashlib.sha256
    ).hexdigest()

    # 3. Compare signatures — use hmac.compare_digest to avoid timing attacks
    if not hmac.compare_digest(signature, new_signature):
        return False

    # 4. Decode the payload: base64 -> bytes -> str -> dict
    try:
        decoded_bytes = base64.urlsafe_b64decode(payload)
        decoded_string = decoded_bytes.decode()
        data = json.loads(decoded_string)
    except Exception:
        # Bad base64 or bad JSON -> token is invalid
        return False

    # 5. Check expiry: reject if expiration time is in the past
    if data["exp"] < time.time():
        return False

    # 6. All checks passed -> return the user id
    return data["user_id"]