import sys
import numpy as np
import pygame
from dataclasses import dataclass
import random


# ==============================================================================
# SIMULATION CONFIGURATION CONSTANTS
# ==============================================================================
@dataclass(frozen=True)
class SimulationConfig:
    """ Sets the global simulation configuation settings. """
    FPS: int = 30
    BLACK: tuple = (0, 0, 0)
    WHITE: tuple = (255, 255, 255)
    RED: tuple = (255, 0, 0)
    GREEN: tuple = (0, 255, 0)
    BLUE: tuple = (0, 0, 255)

    CELL_COUNT = 70
    GENERATIONS: int = 40
    CELL_SIZE = 10
    SCREEN_WIDTH: int = CELL_COUNT * CELL_SIZE
    SCREEN_HEIGHT: int = GENERATIONS * CELL_SIZE


CONFIG = SimulationConfig()


# ==============================================================================
# SETUP AND PHYSICS CALCULATIONS METHODS
# ==============================================================================

def get_8bit_binary(number):
    conversion = f"{number:08b}"
    flipped = conversion[::-1]
    return flipped

def init_state():
    """ Returns a list of random 1's and 0's to fill the first (seed) row. """
    initial_state = np.zeros(CONFIG.CELL_COUNT)
    for i in range(len(initial_state)):
        initial_state[i] = random.choice([0, 1])
    return initial_state

class automaton:
    """  """
    def __init__(self, initial_state, rule):
        self.rule_binary = get_8bit_binary(rule)
        self.automaton = np.zeros((CONFIG.SCREEN_HEIGHT // CONFIG.CELL_SIZE, CONFIG.SCREEN_WIDTH // CONFIG.CELL_SIZE), dtype=np.uint8)
        self.automaton[0] = initial_state


    def update_cells(self):
        index = 1
        while index < len(self.automaton):
            parent_index = index - 1

            N = CONFIG.CELL_COUNT
            child = np.zeros(N)
            for i in range(len(child)):
                left = self.automaton[parent_index][(i-1) % N]
                center = self.automaton[parent_index][i]
                right = self.automaton[parent_index][(i+1) % N]
                base10 = (left * 4) + (center * 2) + (right * 1)
                self.automaton[index][i] = int(self.rule_binary[base10])
            index += 1


# ==============================================================================
# ==============================================================================
# THE MAIN SIMULATION ENGINE
# ==============================================================================
class Simulation:
    """ Execution of sim initiation, logic, math operations, rendering and main 
    run loop.
    """
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((CONFIG.SCREEN_WIDTH, CONFIG.SCREEN_HEIGHT))
        pygame.display.set_caption("Simulation")
        self.clock = pygame.time.Clock()
        self.running = True

        # Create a font object
        self.font = pygame.font.SysFont("Monospace", 14)

        ## Get everything initiated and set up here (one time events)
        self.rule = 30

        initial_state = init_state()
        self.automaton_state = automaton(initial_state, self.rule)

        # for gen in range(CONFIG.GENERATIONS):
        self.automaton_state.update_cells()

    # EVENT HANDLERS
    # ==========================================================================
    def handle_events(self):
        """ Event handlers (button presses and mouse clicks). """
        pygame.key.set_repeat(400, 100)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()  # Get the mouse position
                print(f'Mouse clicked at: x = {x}, y = {y}')  # Print coordinates

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    if self.rule > 0:
                        self.rule -= 1
                        print(self.rule)
                        self.automaton_state.rule_binary = get_8bit_binary(self.rule)
                        self.automaton_state.update_cells()

                if event.key == pygame.K_RIGHT:
                    if self.rule < 255:
                        self.rule += 1
                        print(self.rule)
                        self.automaton_state.rule_binary = get_8bit_binary(self.rule)
                        self.automaton_state.update_cells()


    # UPDATING STATE
    # ==========================================================================
    def update_state(self):
        """  """

        ## Physics updates go here
        
    # RENDERING
    # ==========================================================================
    def render(self):
        """  """
        self.screen.fill(CONFIG.BLACK)

        for r in range(CONFIG.GENERATIONS):
            for c in range(CONFIG.CELL_COUNT):
                if self.automaton_state.automaton[r][c] == 1:
                    pygame.draw.rect(
                        self.screen,
                        CONFIG.WHITE,
                        # FIXED: Column index maps to X axis, Row index maps to Y axis
                        ((c * CONFIG.CELL_SIZE), (r * CONFIG.CELL_SIZE), CONFIG.CELL_SIZE, CONFIG.CELL_SIZE),
                    )

        # Updates the screen with all render changes
        pygame.display.update()

    # RUN SIMULATION
    # ==========================================================================
    def run(self):
        """ Main run loop. What to do each clock tick. """ 
        while self.running:
            self.handle_events()
            self.update_state()
            self.render()
            self.clock.tick(CONFIG.FPS)
            
        pygame.quit()
        sys.exit()


# ==============================================================================
# EXECUTION ENTRY POINT
# ==============================================================================
if __name__ == "__main__":
    simulation = Simulation()
    simulation.run()