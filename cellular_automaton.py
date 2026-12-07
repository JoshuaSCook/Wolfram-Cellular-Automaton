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

    CELL_COUNT: int = 400
    GENERATIONS: int = 200
    CELL_SIZE: int = 4
    SCREEN_WIDTH: int = CELL_COUNT * CELL_SIZE
    SCREEN_HEIGHT: int = GENERATIONS * CELL_SIZE

CONFIG = SimulationConfig()


# ==============================================================================
# SETUP AND PHYSICS CALCULATIONS METHODS
# ==============================================================================

def get_8bit_binary(number):
    """ takes an int number and returns a reversed order binary representation
        as a string.
        """
    conversion = f"{number:08b}"
    flipped = conversion[::-1]
    return flipped

class automaton:
    """ Automaton class that contains the 2d array. Its size is defined to fit
        with the screen size and cell size. The first row represents the seed,
        while all subsequent rows represent the subsequent generations. This
        class handles both the initialization (setting up the empty array and
        creating the seed row) as well as the updating of all subsequent
        generations according to the given rule and seed row. There are 2
        methods to generate a seed: an empty row containing a single centralized
        1, or a row of randomized 1s and 0s.
        """
    def __init__(self, rule):
        """ Initialize the formatted rule and automaton array. """
        self.rule_binary = get_8bit_binary(rule)
        self.automaton = np.zeros((CONFIG.SCREEN_HEIGHT // CONFIG.CELL_SIZE, CONFIG.SCREEN_WIDTH // CONFIG.CELL_SIZE), dtype=np.uint8)

    def init_state(self):
        """ Sets the center value of the initial seed row = 1 """
        initial_seed_state = np.zeros(CONFIG.CELL_COUNT)
        initial_seed_state[CONFIG.CELL_COUNT // 2] = 1
        self.automaton[0] = initial_seed_state
        self.update_cells()

    def randomize_state(self):
        """ Returns a list of random 1s and 0s to fill the first (seed) row. """
        random_initial_state = np.zeros(CONFIG.CELL_COUNT)
        for i in range(len(random_initial_state)):
            random_initial_state[i] = random.choice([0, 1])
        self.automaton[0] = random_initial_state
        self.update_cells()

    def update_cells(self):
        """ Takes the automaton array --> For each cell in each generation after
            the seed (i=0):
                1. Find left, center and right cells from parent gen
                2. Convert 3 bit binary into number, 'base10' (0-7)
                3. Use n as an index to point to value in rule
                4. set cell to new value
            """
        index = 1
        while index < len(self.automaton):
            parent_index = index - 1

            child = np.zeros(CONFIG.CELL_COUNT)
            for i in range(len(child)):
                left = self.automaton[parent_index][(i-1) % CONFIG.CELL_COUNT]
                center = self.automaton[parent_index][i]
                right = self.automaton[parent_index][(i+1) % CONFIG.CELL_COUNT]
                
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
        """ Initialize pygame. """
        pygame.init()
        self.screen = pygame.display.set_mode((CONFIG.SCREEN_WIDTH, CONFIG.SCREEN_HEIGHT))
        pygame.display.set_caption("WOLFRAM'S CELLULAR AUTOMATON: " + str(CONFIG.SCREEN_WIDTH) + " x " + str(CONFIG.SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True

        # Create a font object
        self.font = pygame.font.SysFont("Monospace", 36, bold=True)

        # Get everything initiated and set up here (one time events)
        self.rule = 30
        self.automaton_state = automaton(self.rule)
        self.automaton_state.init_state()

        self.evolving = False

    # EVENT HANDLERS
    # ==========================================================================
    def handle_events(self):
        """ Event handlers (button presses and mouse clicks). """
        pygame.key.set_repeat(400, 100)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # KEYPRESSES
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    if self.rule > 0:
                        self.rule -= 1
                        self.automaton_state.rule_binary = get_8bit_binary(self.rule)
                        self.automaton_state.init_state()

                if event.key == pygame.K_RIGHT:
                    if self.rule < 255:
                        self.rule += 1
                        self.automaton_state.rule_binary = get_8bit_binary(self.rule)
                        self.automaton_state.init_state()

                if event.key == pygame.K_UP:
                    self.automaton_state.init_state()

                if event.key == pygame.K_DOWN:
                    self.automaton_state.randomize_state()

                if event.key == pygame.K_t:
                    self.evolving = not self.evolving

    # PHYSICS
    # ==========================================================================
    def random_bit_flip(self):
        """"""
        random_index = random.randint(0, CONFIG.CELL_COUNT - 1)
    
        self.automaton_state.automaton[0][random_index] = random.choice([0, 1])
        self.automaton_state.update_cells()


    # RENDERING
    # ==========================================================================
    def render(self):
        """ Render all objects: colored blocks and rule text. """
        self.screen.fill(CONFIG.BLACK)

        # Render cells with value = 1 with a colored block
        for r in range(CONFIG.GENERATIONS):
            for c in range(CONFIG.CELL_COUNT):
                if self.automaton_state.automaton[r][c] == 1:
                    pygame.draw.rect(
                        self.screen,
                        CONFIG.BLUE,
                        ((c * CONFIG.CELL_SIZE), (r * CONFIG.CELL_SIZE), CONFIG.CELL_SIZE, CONFIG.CELL_SIZE),
                    )

        # Text Shadow
        rule_text = self.font.render("RULE: " + str(self.rule), True, CONFIG.BLACK)
        self.screen.blit(rule_text, (16, 16))

        # Text
        rule_text = self.font.render("RULE: " + str(self.rule), True, CONFIG.RED)
        self.screen.blit(rule_text, (18, 18))

        # Updates the screen with all render changes
        pygame.display.update()

    # RUN SIMULATION
    # ==========================================================================
    def run(self):
        """ Main run loop. What to do each clock tick. """ 
        while self.running:
            self.handle_events()
            if self.evolving == True:
                self.random_bit_flip()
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

# FUTURE ADDITIONS
# Render one line per frame