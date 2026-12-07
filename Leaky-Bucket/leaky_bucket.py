
def leaky_bucket(bucket_size, output_rate, packets):
    bucket = 0

    print("\nPacket\tIncoming\tSent\tDropped\tRemaining")

    for i, packet in enumerate(packets, start=1):
        if bucket + packet <= bucket_size:
            bucket += packet
            dropped = 0
        else:
            dropped = bucket + packet - bucket_size
            bucket = bucket_size

        sent = min(bucket, output_rate)
        bucket -= sent

        print(f"{i}\t{packet}\t\t{sent}\t{dropped}\t{bucket}")

    while bucket > 0:
        sent = min(bucket, output_rate)
        bucket -= sent
        print(f"-\t-\t\t{sent}\t0\t{bucket}")


bucket_size = int(input("Enter bucket capacity: "))
output_rate = int(input("Enter output rate: "))

n = int(input("Enter number of packets: "))

packets = []

for i in range(n):
    packet = int(input(f"Enter size of packet {i+1}: "))
    packets.append(packet)

leaky_bucket(bucket_size, output_rate, packets)
