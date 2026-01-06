import sys

def sid_to_string(sid_bytes):
    revision = sid_bytes[0]
    subauth_count = sid_bytes[1]
    identifier_authority = int.from_bytes(sid_bytes[2:8], byteorder='big')
    sub_authorities = []
    for i in range(subauth_count):
        sub_authorities.append(int.from_bytes(sid_bytes[8+i*4:12+i*4], byteorder='little'))
    return f"S-{revision}-{identifier_authority}-{'-'.join(map(str, sub_authorities))}"

if __name__ == "__main__":
    hex_sid = sys.argv[1]
    sid_bytes = bytes.fromhex(hex_sid)
    print(sid_to_string(sid_bytes))
