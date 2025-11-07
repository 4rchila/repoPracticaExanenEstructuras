def fnv1_hash(texto):
    FNV_prime = 16777619
    offset_basis = 2166136261
    hash_value = offset_basis

    for byte in texto.encode('utf-8'):
        hash_value = (hash_value * FNV_prime) % (2**32)
        hash_value ^= byte

    return hash_value
