import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks


def create_demo_spectrum():
    velocity = np.linspace(-250, 250, 1000)

    spectrum = (
        10 * np.exp(-0.5 * ((velocity + 80) / 20) ** 2)
        + 13 * np.exp(-0.5 * ((velocity - 40) / 25) ** 2)
        + np.random.normal(0, 0.4, velocity.size)
    )

    return velocity, spectrum


velocity, spectrum = create_demo_spectrum()

peaks, _ = find_peaks(spectrum, prominence=1.2)

plt.figure(figsize=(8, 4))
plt.plot(velocity, spectrum)
plt.scatter(velocity[peaks], spectrum[peaks], color="red")
plt.xlabel("Line-of-sight velocity (km/s)")
plt.ylabel("Brightness temperature")
plt.title("Synthetic HI 21 cm Spectrum")
plt.grid(True)
plt.show()
