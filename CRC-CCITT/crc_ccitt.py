
def crc_ccitt(data):
    polynomial = 0x1021
    crc = 0xFFFF

    for byte in data:
        crc ^= byte << 8

        for i in range(8):
            if crc & 0x8000:
                crc = (crc << 1) ^ polynomial
            else:
                crc = crc << 1

            crc &= 0xFFFF

    return crc


# Sender side
message = input("Enter the data: ")

data = message.encode()

crc = crc_ccitt(data)

crc_code = format(crc, '016b')

print("\nSender Side")
print("Original Data:", message)
print("CRC (Hex):", format(crc, '04X'))
print("CRC (Binary):", crc_code)

# Append CRC to data
frame = data + crc.to_bytes(2, byteorder='big')

print("Transmitted Frame:", ''.join(format(b, '08b') for b in frame))

# Receiver side
received_crc = crc_ccitt(frame)

print("\nReceiver Side")

if received_crc == 0:
    print("No error detected.")
else:
    print("Error detected in received data.")
