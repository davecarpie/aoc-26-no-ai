from abc import ABC, abstractmethod
from dataclasses import dataclass
import re
from itertools import product

class Operator(ABC):
    @abstractmethod
    def apply(self, screen):
        pass

@dataclass(frozen=True)
class Append(Operator):
    n: int
    def apply(self, screen):
        return int(str(screen)+str(self.n))

@dataclass(frozen=True)
class Mulitply(Operator):
    n: int
    def apply(self, screen):
        return screen * self.n

@dataclass(frozen=True)
class Divide(Operator):
    n: int
    def apply(self, screen):
        return screen // self.n

@dataclass(frozen=True)
class Replace(Operator):
    before: int
    after: int
    def apply(self, screen):
        return int(str(screen).replace(str(self.before), str(self.after)))

@dataclass(frozen=True)
class Oct(Operator):
    def apply(self, screen):
        return int(str(oct(screen))[2:])

@dataclass(frozen=True)
class Bksp(Operator):
    def apply(self, screen):
        screen_str = str(screen)
        if len(screen_str) <= 1:
            return 0
        return int(screen_str[:-1])

@dataclass(frozen=True)
class Noop(Operator):
    def apply(self, screen):
        return screen


append_regex = re.compile(r"\[(\d+)\]")
mulitply_regex = re.compile(r"\[\*(\d+)\]")
divide_regex = re.compile(r"\[/(\d+)\]")
replace_regex = re.compile(r"\[(\d+)->(\d+)\]")
oct_regex = re.compile(r"\[oct\]")
bksp_regex = re.compile(r"\[bksp\]")

def create_operator(button_str):
    if (match := re.match(append_regex, button_str)):
        return Append(int(match.group(1)))
    if (match := re.match(mulitply_regex, button_str)):
        return Mulitply(int(match.group(1)))
    if (match := re.match(divide_regex, button_str)):
        return Divide(int(match.group(1)))
    if (match := re.match(replace_regex, button_str)):
        return Replace(int(match.group(1)), int(match.group(2)))
    if (match := re.match(oct_regex, button_str)):
        return Oct()
    if (match := re.match(bksp_regex, button_str)):
        return Bksp()
    raise Exception("No Match " + button_str)

with open('in.txt','r') as f:
    buttons = [create_operator(x) for x in f.read().split()]

all_values = set()

values_to_op_on = {0}

while values_to_op_on:
    new_values = set()
    all_values.update(values_to_op_on)
    for val in values_to_op_on:
        for button in buttons:
            new_val = button.apply(val)
            if not new_val in all_values and len(str(new_val)) <= 4:
                new_values.add(new_val)

    values_to_op_on = new_values

print(sum(all_values))