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
    FPS: int = 60
    BLACK: tuple = (0, 0, 0)
    WHITE: tuple = (255, 255, 255)
    RED: tuple = (255, 0, 0)
    GREEN: tuple = (0, 255, 0)
    BLUE: tuple = (0, 0, 255)

    CELL_COUNT = 10
    GENERATIONS: int = 8
    CELL_SIZE = 100
    SCREEN_WIDTH: int = CELL_COUNT * CELL_SIZE
    SCREEN_HEIGHT: int = GENERATIONS * CELL_SIZE


CONFIG = SimulationConfig()


# ==============================================================================
# SETUP AND PHYSICS CALCULATIONS METHODS
# ==============================================================================

def get_6bit_binary(number):
    return f"{number:06b}"

def init_state():
    initial_state = np.zeros(CONFIG.CELL_COUNT)
    for i in range(len(initial_state)):
        initial_state[i] = random.choice([0, 1])
    
    return initial_state

class automaton:
    """  """
    def __init__(self, initial_state, rule):
        self.rule_binary = get_6bit_binary(rule)
        self.automaton = np.zeros((CONFIG.SCREEN_HEIGHT // CONFIG.CELL_SIZE, CONFIG.SCREEN_WIDTH // CONFIG.CELL_SIZE), dtype=np.uint8)
        self.automaton[0] = initial_state
        print(self.automaton)

    def determine_next_generation(self, previous_generation):
        next_generation = np.zeros(CONFIG.CELL_COUNT)
        N = CONFIG.CELL_COUNT
        for i in range(len(next_generation)):
            left = previous_generation[(i-1) % N]
            center = previous_generation[i]
            right = previous_generation[(i+1) % N]
            n = (left * 4) + (center * 2) + (right * 1)
            next_generation[i] = int(n)
        return next_generation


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
        rule = 30
        rule_binary = get_6bit_binary(rule)
        print(type(rule_binary))
        print(rule_binary)

        initial_state = init_state()
        self.automaton_state = automaton(initial_state, rule)

        # for gen in range(CONFIG.GENERATIONS):
        next = self.automaton_state.determine_next_generation(self.automaton_state.automaton[0])
        print(next)

    # EVENT HANDLERS
    # ==========================================================================
    def handle_events(self):
        """ Event handlers (button presses and mouse clicks). """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()  # Get the mouse position
                print(f'Mouse clicked at: x = {x}, y = {y}')  # Print coordinates

        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT]:
            pass

        if keys[pygame.K_RIGHT]:
            pass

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
                        (255, 0, 0),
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