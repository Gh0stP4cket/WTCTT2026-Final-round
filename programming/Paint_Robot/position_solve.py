def simulate_robot(filename="input.txt"):
    x, y = 0, 0
    pen_state = "UP"
    painted = set()

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            cmd = line.strip()
            if not cmd:
                continue

            if cmd == "PEN DOWN":
                pen_state = "DOWN"
                painted.add((x, y)) 
            elif cmd == "PEN ERASE":
                pen_state = "ERASE"
                painted.discard((x, y)) 
            elif cmd == "PEN UP":
                pen_state = "UP"
            else:
                parts = cmd.split()
                direction = parts[0]
                steps = int(parts[1])

                dx, dy = 0, 0
                if direction == "U":
                    dy = 1
                elif direction == "D":
                    dy = -1
                elif direction == "L":
                    dx = -1
                elif direction == "R":
                    dx = 1

                for _ in range(steps):
                    x += dx
                    y += dy
                    if pen_state == "DOWN":
                        painted.add((x, y))
                    elif pen_state == "ERASE":
                        painted.discard((x, y))

    return painted, (x, y)


if __name__ == "__main__":
    painted_cells, final_pos = simulate_robot("solution/input.txt")
    print(f"ตำแหน่งสุดท้าย: {final_pos}")
    print(f"จำนวนช่องที่ถูกระบายสีทั้งหมด: {len(painted_cells)}")
    print(f"พิกัดช่องที่ถูกระบายสี: {sorted(painted_cells)}")
