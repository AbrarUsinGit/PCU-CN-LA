import matplotlib.pyplot as plt

# Basic TCP congestion-control simulation (window measured in segments)
cwnd = 1
ssthresh = 8
loss_at_rtt = 10

rtts = []
cwnd_values = []

for rtt in range(1, 16):
    if rtt == loss_at_rtt:
        ssthresh = max(cwnd // 2, 1)
        cwnd = ssthresh
        print(f"RTT {rtt}: packet loss, cwnd reduced to {cwnd}")
    elif cwnd < ssthresh:
        print(f"RTT {rtt}: Slow Start, cwnd = {cwnd}")
    else:
        print(f"RTT {rtt}: Congestion Avoidance, cwnd = {cwnd}")

    rtts.append(rtt)
    cwnd_values.append(cwnd)

    if rtt != loss_at_rtt:
        if cwnd < ssthresh:
            cwnd *= 2  # Slow Start: exponential increase
        else:
            cwnd += 1  # Congestion Avoidance: linear increase

plt.plot(rtts, cwnd_values, marker="o")
plt.title("TCP Congestion Control")
plt.xlabel("Round Trip Time (RTT)")
plt.ylabel("Congestion Window (segments)")
plt.grid(True)
plt.show()
