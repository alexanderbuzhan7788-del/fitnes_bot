import tkinter as tk
import random

W, H = 800, 600
N = 200
F = 200
SPEED = 6
Z_NEAR, Z_FAR = 20, 800

def new_star():
    return [random.uniform(-W/2, W/2),
            random.uniform(-H/2, H/2),
            random.uniform(Z_NEAR, Z_FAR)]

stars = [new_star() for _ in range(N)]

root = tk.Tk()
cv = tk.Canvas(root, width=W, height=H, bg="black")
cv.pack()

def animate():
    cv.delete("all")
    for s in stars:
        x, y, z = s
        z -= SPEED
        if z <= Z_NEAR:
            s[:] = new_star()
            continue
        s[2] = z
        k = F / z
        sx = int(W/2 + x * k)
        sy = int(H/2 + y * k)
        if 0 <= sx < W and 0 <= sy < H:
            size = max(1, min(6, int(150 / z)))
            cv.create_oval(sx-size, sy-size, sx+size, sy+size, fill="white", outline="")
    root.after(16, animate)

animate()
root.mainloop()
