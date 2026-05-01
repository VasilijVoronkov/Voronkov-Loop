import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --- АРХИТЕКТУРА ПЕТЛИ ВОРОНКОВА (VORONKOV LOOP CORE) ---
class VoronkovAttractor:
    def __init__(self, num_particles=100, resonance_radius=1.0, gap=0.2):
        self.num_p = num_particles
        self.r_target = resonance_radius
        self.gap = gap
        # Стартуем из полного хаоса (High Entropy State)
        self.pos = np.random.uniform(-3, 3, (num_particles, 2))
        self.vel = np.random.normal(0, 0.1, (num_particles, 2))

    def update(self):
        for i in range(self.num_p):
            dist = np.linalg.norm(self.pos[i])
            
            # ПРЕДИКТИВНЫЙ ЛЮФТ (The Gap Logic)
            # Если частица вне резонанса - включается "Воронка"
            error = dist - self.r_target
            
            if abs(error) > self.gap:
                # Вектор на центр (Всасывание энтропии)
                direction = -self.pos[i] / dist
                # Центробежная коррекция (Петля возврата)
                tangent = np.array([-self.pos[i][1], self.pos[i][0]]) / dist
                self.vel[i] = direction * 0.1 + tangent * 0.05
            else:
                # ВНУТРИ РЕЗОНАНСА: Идеальная тишина / Стабильный ход
                tangent = np.array([-self.pos[i][1], self.pos[i][0]]) / dist
                self.vel[i] = tangent * 0.02 # Чистое вращение
            
            # Добавляем дребезг (Natural Noise)
            self.vel[i] += np.random.normal(0, 0.01, 2)
            self.pos[i] += self.vel[i]

# --- ВИЗУАЛИЗАЦИЯ (ENGLISH INTERFACE) ---
vortex = VoronkovAttractor(num_particles=200)
fig, ax = plt.subplots(figsize=(8, 8), facecolor='black')
ax.set_xlim(-4, 4)
ax.set_ylim(-4, 4)
ax.axis('off')

scat = ax.scatter([], [], s=10, c='cyan', alpha=0.6, edgecolors='none')
circle = plt.Circle((0, 0), 1.0, color='blue', fill=False, linestyle='--', alpha=0.3)
ax.add_artist(circle)

def init():
    scat.set_offsets(np.empty((0, 2)))
    return scat,

def animate(i):
    vortex.update()
    scat.set_offsets(vortex.pos)
    # Цвет меняется от расстояния: чем ближе к центру, тем "стабильнее" (зеленее)
    dists = np.linalg.norm(vortex.pos, axis=1)
    colors = plt.cm.viridis(1 / (dists + 0.1))
    scat.set_color(colors)
    return scat,

ani = FuncAnimation(fig, animate, frames=200, init_func=init, blit=True, interval=30)
plt.title("VORONKOV ATTRACTOR: DYNAMIC ENTROPY SHEDDING", color='white', fontsize=14)
plt.show()
