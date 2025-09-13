import random
import time

from robots.aggresivebot import AggressiveBot
from robots.defenderbot import DefenderBot
from robots.energybot import EnergyBot
from robots.robot import Robot


class BattleArena:
    def __init__(self, bots: list[Robot]):
        self.bots = bots

    def count_alive(self):
        return len([b for b in self.bots if b.is_alive()])

    def choose_two_alive(self):
        alive = [b for b in self.bots if b.is_alive()]
        return random.sample(alive, 2)

    def print_status(self):
        print("\n")
        for b in self.bots:
            b.status()

    def count_with_energy(self):
        return len([b for b in self.bots if b.energy > 0 and b.health > 0])

    def get_alive_bot(self):
        for bot in self.bots:
            if bot.is_alive():
                return bot
        return None

    def start_battle(self):
        round_number = 1
        print("Battle start\n")
        while self.count_alive() > 1:
            print(f"\nRound {round_number}")
            attacker, target = self.choose_two_alive()
            print(f"{attacker.name} VS {target.name}\n")
            attacker.attack(target)
            target.attack(attacker)
            self.print_status()
            if self.count_with_energy() == 0:
                print("Battle ended. No winner")
                return
            round_number += 1
            time.sleep(1)
        winner = self.get_alive_bot()
        print(f"Winner: {winner.name}")

bots = [
    DefenderBot("DefBot", health=120, damage=8),
    EnergyBot("EnyBot", health=110, damage=9),
    AggressiveBot("AggBot", health=90, damage=10),
    Robot("DefaultRObot")
]
arena = BattleArena(bots)
arena.start_battle()