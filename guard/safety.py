import sys, json, hashlib

def hash_id(patient_id):
    return hashlib.sha256(str(patient_id).encode()).hexdigest()

def validate(payload):
    required = ['patient_id', 'vitals']
    missing = [k for k in required if k not in payload]
    if missing:
        raise ValueError(f"Missing fields: {missing}")
    # Log audit (redacted)
    redacted = payload.copy()
    redacted['patient_id'] = hash_id(payload['patient_id'])
    print(json.dumps({
        'event': 'audit',
        'patient_hash': redacted['patient_id'],
        'timestamp': __import__('time').time()
    }))
    sys.stdout.flush()
    return True
