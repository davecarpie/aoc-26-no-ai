import re
from abc import ABC, abstractmethod
from dataclasses import dataclass
import numpy as np 
from z3 import Real, Solver, sat

loc_re = re.compile(r"(\w+) is at (\d+),(\d+)")
btwn_re = re.compile(r"(\w+) is between (\w+) and (\w+)")
offset_re = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")

with open("in.txt", "r") as f:
    lines = f.read().splitlines()

solver_vars = {}
def create_or_get(name: str):
    if name not in solver_vars:
        print(f"Registering {name} to solver")
        solver_vars[name] = (Real(f"{name}_x"), Real(f"{name}_y"))

    return solver_vars[name]

@dataclass
class Instruction(ABC):
    name: str
    # cached: np.array = None

    def resolve(self):
        return self.solve()
        # if self.cached is None:
        #     try:
        #         self.cached = self.solve()
        #     except KeyError as e:
        #         print(f"Nothing to resolve for ${e}")

        
        return self.cached

    @abstractmethod
    def solve(self):
        pass

    @abstractmethod
    def add_to_solver(self, s: Solver):
        pass

@dataclass
class Location(Instruction):
    location: np.array
    def solve(self):
        return self.location

    def add_to_solver(self, s):
        x, y = create_or_get(self.name)
        s.add(x == self.location[0])
        s.add(y == self.location[1])

@dataclass
class Offset(Instruction):
    offset: np.array
    offset_from: str
    def solve(self):
        offset_from = instructions[self.offset_from].resolve()
        if offset_from is None:
            return None
        
        return offset_from + self.offset

    def add_to_solver(self, s):
        own_x, own_y = create_or_get(self.name)
        other_x, other_y = create_or_get(self.offset_from)

        s.add(other_x + self.offset[0] == own_x)
        s.add(other_y + self.offset[1] == own_y)

@dataclass
class Between(Instruction):
    a: str
    b: str
    def solve(self):
        a = instructions[self.a].resolve()
        b = instructions[self.b].resolve()
        
        if a is None or b is None:
            return None

        return  (a + b) / 2

    def add_to_solver(self, s):
        own_x, own_y = create_or_get(self.name)
        a_x, a_y = create_or_get(self.a)
        b_x, b_y = create_or_get(self.b)

        s.add(a_x + b_x == 2 * own_x)
        s.add(a_y + b_y == 2 * own_y)


def create_instruction(line):
    if (match := re.match(loc_re, line)):
        return Location(match.group(1), np.array([int(match.group(2)), int(match.group(3))]))
    if (match := re.match(offset_re, line)):
        return Offset(match.group(1), np.array([int(match.group(2)), int(match.group(3))]), match.group(4))
    if (match := re.match(btwn_re, line)):
        return Between(match.group(1), match.group(2), match.group(3))
    

instructions = [create_instruction(line) for line in lines]

s: Solver = Solver()
for instruction in instructions:
    instruction.add_to_solver(s)

assert s.check() == sat, f"Model not saturated"
m = s.model()
attrs = {d.name(): m[d] for d in m.decls()}

print(f"X at {attrs['X_x']},{attrs['X_y']}")