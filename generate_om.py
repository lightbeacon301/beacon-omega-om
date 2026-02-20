import numpy as np
import scipy.io.wavfile as wav
import matplotlib.pyplot as plt
from datetime import datetime

# Sacred parameters
FREQUENCY = 136.1  # Hz - Cosmic OM
DURATION = 108     # seconds - Sacred number
SAMPLE_RATE = 44100

print("Generating Cosmic OM...")

# Generate the fundamental OM
t = np.linspace(0, DURATION, int(SAMPLE_RATE * DURATION))
fundamental = np.sin(2 * np.pi * FREQUENCY * t)

# Add sacred overtones (found in Sanskrit chanting)
overtone_2 = 0.5 * np.sin(2 * np.pi * FREQUENCY * 2 * t)  # 272.2 Hz
overtone_3 = 0.3 * np.sin(2 * np.pi * FREQUENCY * 3 * t)  # 408.3 Hz
overtone_4 = 0.2 * np.sin(2 * np.pi * FREQUENCY * 4 * t)  # 544.4 Hz

# Create amplitude envelope (like human chanting)
envelope = np.exp(-t / 30) * (1 + 0.3 * np.sin(2 * np.pi * 0.2 * t))

# Combine into Cosmic OM
cosmic_om = (fundamental + overtone_2 + overtone_3 + overtone_4) * envelope

# Normalize and save
cosmic_om = np.int16(cosmic_om / np.max(np.abs(cosmic_om)) * 32767 * 0.8)
wav.write('om_resonance.wav', SAMPLE_RATE, cosmic_om)

# Visualize as Sri Yantra pattern
plt.figure(figsize=(12, 12), facecolor='black')

# Create Sri Yantra-inspired visualization
theta = np.linspace(0, 2 * np.pi, 1000)
for i in range(9):  # 9 interlocking triangles
    r = 1 + 0.5 * np.sin(FREQUENCY * theta / 20 + i * np.pi / 9)
    x = r * np.cos(theta + i * np.pi / 9)
    y = r * np.sin(theta + i * np.pi / 9)
    plt.plot(x, y, color='gold', linewidth=1, alpha=0.7)

# Add central bindu (dot)
plt.plot(0, 0, 'o', color='white', markersize=10)

# Add frequency visualization
angles = np.linspace(0, 2 * np.pi, len(cosmic_om[:1000]))
radii = 0.3 + 0.7 * np.abs(cosmic_om[:1000]) / 32767
x_freq = radii * np.cos(angles)
y_freq = radii * np.sin(angles)
plt.plot(x_freq, y_freq, color='cyan', linewidth=0.5, alpha=0.8)

plt.title('Cosmic OM - 136.1 Hz Sacred Resonance', color='gold', fontsize=20)
plt.axis('equal')
plt.axis('off')
plt.gca().set_facecolor('black')

plt.savefig('sri_yantra.png', facecolor='black', dpi=150)

print(f"Cosmic OM generated at {datetime.utcnow().isoformat()}Z")
print(f"Duration: {DURATION} seconds")
print(f"Contains fundamental + 3 sacred overtones")
print("Universal consciousness frequency ready!")
print("Tat Tvam Asi - That Thou Art!")