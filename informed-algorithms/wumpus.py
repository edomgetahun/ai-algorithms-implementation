from collections import deque

# Directions ordered clockwise: Right (0), Down (1), Left (2), Up (3)
DIRECTIONS = [(1, 0), (0, -1), (-1, 0), (0, 1)]
DIR_NAMES = ["Right", "Down", "Left", "Up"]


class WumpusWorld:
   

    def __init__(self, wumpus=(1, 3), gold=(2, 3), pits=((3, 1), (3, 3), (4, 4))):
        self.size = 4
        self.wumpus = wumpus
        self.wumpus_alive = True
        self.gold = gold
        self.gold_grabbed = False
        self.pits = set(pits)

        self.agent_pos = (1, 1)
        self.agent_dir = 0  
        self.has_arrow = True
        self.alive = True
        self.climbed_out = False
        self.score = 0

    def adjacent(self, pos):
        x, y = pos
        neighbors = []
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 1 <= x + dx <= self.size and 1 <= y + dy <= self.size:
                neighbors.append((x + dx, y + dy))
        return neighbors

    def get_percept(self, bump=False, scream=False):
       
        adj = self.adjacent(self.agent_pos)
        stench = "Stench" if (self.wumpus in adj or self.agent_pos == self.wumpus) else None
        breeze = None
        for p in self.pits:
            if p in adj:
                breeze = "Breeze"
            break
        glitter = "Glitter" if (not self.gold_grabbed and self.agent_pos == self.gold) else None
        return [
            stench,
            breeze,
            glitter,
            "Bump" if bump else None,
            "Scream" if scream else None,
        ]

    def step(self, action):
        
        if not self.alive or self.climbed_out:
            return self.get_percept(), True

        self.score -= 1
        bump = False
        scream = False

        if action == "TurnLeft":
            self.agent_dir = (self.agent_dir - 1) % 4
        elif action == "TurnRight":
            self.agent_dir = (self.agent_dir + 1) % 4
        elif action == "Forward":
            dx, dy = DIRECTIONS[self.agent_dir]
            nx, ny = self.agent_pos[0] + dx, self.agent_pos[1] + dy
            if 1 <= nx <= self.size and 1 <= ny <= self.size:
                self.agent_pos = (nx, ny)
                if self.agent_pos in self.pits or (self.wumpus_alive and self.agent_pos == self.wumpus):
                    self.alive = False
                    self.score -= 1000
                    return self.get_percept(), True
            else:
                bump = True
        elif action == "Grab":
            if not self.gold_grabbed and self.agent_pos == self.gold:
                self.gold_grabbed = True
        elif action == "Shoot":
            if self.has_arrow:
                self.has_arrow = False
                self.score -= 10
                dx, dy = DIRECTIONS[self.agent_dir]
                cx, cy = self.agent_pos
                while 1 <= cx <= self.size and 1 <= cy <= self.size:
                    if self.wumpus_alive and (cx, cy) == self.wumpus:
                        self.wumpus_alive = False
                        scream = True
                        break
                    cx += dx
                    cy += dy
        elif action == "Climb":
            if self.agent_pos == (1, 1):
                self.climbed_out = True
                if self.gold_grabbed:
                    self.score += 1000
                return self.get_percept(), True

        return self.get_percept(bump=bump, scream=scream), False


class WumpusKnowledgeBase:
    

    def __init__(self, size=4):
        self.size = size
        self.visited = set()
        self.safe = {(1, 1)}
        self.no_pit = {(1, 1)}
        self.no_wumpus = {(1, 1)}
        self.pit_clauses = []     
        self.wumpus_clauses = []  
        self.known_pits = set()
        self.known_wumpus = None
        self.wumpus_dead = False

    def adjacent(self, pos):
        x, y = pos
        neighbors = []
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 1 <= x + dx <= self.size and 1 <= y + dy <= self.size:
                neighbors.append((x + dx, y + dy))
        return neighbors

    def tell(self, pos, percept):
        
        stench, breeze, _, _, scream = percept
        self.visited.add(pos)
        self.no_pit.add(pos)
        self.no_wumpus.add(pos)
        self.safe.add(pos)

        if scream:
            self.wumpus_dead = True

        adj = self.adjacent(pos)

        
        if stench is None:
            for room in adj:
                self.no_wumpus.add(room)
        elif not self.wumpus_dead:
            self.wumpus_clauses.append(set(adj))

        if breeze is None:
            for room in adj:
                self.no_pit.add(room)
        else:
            self.pit_clauses.append(set(adj))

        self._infer()

    def _infer(self):
      
        if not self.wumpus_dead and self.known_wumpus is None:
            for clause in self.wumpus_clauses:
                remaining = clause - self.no_wumpus
                if len(remaining) == 1:
                    self.known_wumpus = next(iter(remaining))
                    break

        
        for clause in self.pit_clauses:
            remaining = clause - self.no_pit
            if len(remaining) == 1:
                self.known_pits.add(next(iter(remaining)))

        
        for x in range(1, self.size + 1):
            for y in range(1, self.size + 1):
                room = (x, y)
                wumpus_safe = self.wumpus_dead or (room in self.no_wumpus)
                if room in self.no_pit and wumpus_safe:
                    self.safe.add(room)


class KnowledgeBasedAgent:
   

    def __init__(self, world):
        self.world = world
        self.kb = WumpusKnowledgeBase(world.size)
        self.plan = []

    def _plan_path(self, start, start_dir, goals):
        """BFS over known OK rooms to find shortest action sequence to any goal."""
        queue = deque([(start, start_dir, [])])
        seen = {(start, start_dir)}

        while queue:
            pos, d, actions = queue.popleft()
            if pos in goals and actions:
                return actions

            # forward
            dx, dy = DIRECTIONS[d]
            nx, ny = pos[0] + dx, pos[1] + dy
            if (nx, ny) in self.kb.safe and ((nx, ny), d) not in seen:
                seen.add(((nx, ny), d))
                queue.append(((nx, ny), d, actions + ["Forward"]))

            # turn left / turn right
            for turn, nd in (("TurnLeft", (d - 1) % 4), ("TurnRight", (d + 1) % 4)):
                if (pos, nd) not in seen:
                    seen.add((pos, nd))
                    queue.append((pos, nd, actions + [turn]))

        return None

    def run(self, max_steps=100):
        
        percept = self.world.get_percept()
        self.kb.tell(self.world.agent_pos, percept)
        history = [(self.world.agent_pos, percept, "Start")]

        for _ in range(max_steps):
            if not self.world.alive or self.world.climbed_out:
                break

            if not self.plan:
                if percept[2] == "Glitter" and not self.world.gold_grabbed:
                    self.plan.append("Grab")
                elif self.world.gold_grabbed:
                    if self.world.agent_pos == (1, 1):
                        self.plan.append("Climb")
                    else:
                        to_exit = self._plan_path(self.world.agent_pos, self.world.agent_dir, {(1, 1)})
                        self.plan.extend(to_exit + ["Climb"] if to_exit else ["Climb"])
                else:
                    unvisited_safe = self.kb.safe - self.kb.visited
                    if unvisited_safe:
                        path = self._plan_path(self.world.agent_pos, self.world.agent_dir, unvisited_safe)
                        if path:
                            self.plan.extend(path)
                    if not self.plan:
                        
                        if self.world.agent_pos == (1, 1):
                            self.plan.append("Climb")
                        else:
                            to_exit = self._plan_path(self.world.agent_pos, self.world.agent_dir, {(1, 1)})
                            self.plan.extend(to_exit + ["Climb"] if to_exit else ["Climb"])

            action = self.plan.pop(0)
            percept, done = self.world.step(action)
            self.kb.tell(self.world.agent_pos, percept)
            history.append((self.world.agent_pos, percept, action))
            if done:
                break

        return history


if __name__ == "__main__":
    
    env = WumpusWorld(wumpus=(1, 3), gold=(2, 3), pits=((3, 1), (3, 3), (4, 4)))
    agent = KnowledgeBasedAgent(env)
    trace = agent.run()

    for step_idx, (pos, percept, action) in enumerate(trace):
        print(f"Step {step_idx:2d} | Action: {action:10s} | Pos: {pos} | Percept: {percept}")

    print("-" * 60)
    print(f"Deduced Wumpus: {agent.kb.known_wumpus}")
    print(f"Gold grabbed: {env.gold_grabbed} | Climbed out: {env.climbed_out} | Score: {env.score}")
