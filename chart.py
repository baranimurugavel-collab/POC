import matplotlib.pyplot as plt

status = ["Completed", "Cancelled", "Ongoing"]
counts = [320, 45, 78]

plt.figure(figsize=(6,4))
plt.bar(status, counts)
plt.title("Cab Booking Status")
plt.ylabel("Number of Bookings")
plt.tight_layout()
plt.savefig("cab_booking_status_chart.png")
plt.close()
