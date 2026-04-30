import random
import sys

# --- CONFIGURATION ---
POPULATION_SIZE = 50
GENE_LENGTH = 5 
MUTATION_RATE = 0.1

class Bot:
    def __init__(self, genes=None):
        # [Strength, Agility, Intelligence, Stamina, Luck]
        self.genes = genes if genes else [random.randint(0, 100) for _ in range(GENE_LENGTH)]
        self.fitness = 0

    def calculate_fitness(self, target):
        total_stats = sum(self.genes)
        difference = abs(target - total_stats)
        self.fitness = 1 / (difference + 1)

class GeneticEvolution:
    def __init__(self, target_power):
        self.target_power = target_power
        self.population = [Bot() for _ in range(POPULATION_SIZE)]
        self.generation = 0

    def evolve_step(self):
        for bot in self.population:
            bot.calculate_fitness(self.target_power)
        
        self.population.sort(key=lambda x: x.fitness, reverse=True)
        best_bot = self.population[0]
        
        new_population = [self.population[0], self.population[1]] # Elitism
        
        while len(new_population) < POPULATION_SIZE:
            p1 = self.selection()
            p2 = self.selection()
            child = Bot(self.crossover(p1, p2))
            self.mutate(child)
            new_population.append(child)
            
        self.population = new_population
        self.generation += 1
        return best_bot

    def selection(self):
        tournament = random.sample(self.population, 3)
        return max(tournament, key=lambda x: x.fitness)

    def crossover(self, p1, p2):
        point = random.randint(1, GENE_LENGTH - 1)
        return p1.genes[:point] + p2.genes[point:]

    def mutate(self, bot):
        for i in range(GENE_LENGTH):
            if random.random() < MUTATION_RATE:
                bot.genes[i] = random.randint(0, 100)

def run_simulation():
    """Prompts the user for a target and runs the GA."""
    try:
        target = int(input("\nSet the Target Power Level for this boss (e.g., 250): "))
    except ValueError:
        print("Invalid input. Using default 300.")
        target = 300

    print(f"--- Evolving Boss for Power Level {target} ---")
    evo = GeneticEvolution(target)
    
    # Run until perfect or 1000 generations
    while evo.generation < 1000:
        best = evo.evolve_step()
        if sum(best.genes) == target:
            print(f"SUCCESS! Generation {evo.generation}")
            print(f"Final Stats: {best.genes} (Total: {sum(best.genes)})")
            break
        
        # Print progress every 20 generations
        if evo.generation % 20 == 0:
            print(f"Gen {evo.generation}: Current best total is {sum(best.genes)}")

# --- THE INTERACTIVE LOOP ---
if __name__ == "__main__":
    running = True
    while running:
        # 1. Run the actual algorithm
        run_simulation()
        
        # 2. Prompt the user to go again
        print("-" * 30)
        choice = input("Would you like to run the algorithm again? (type 'yes' to continue): ").strip().lower()
        
        if choice != "yes":
            print("Exiting Genetic Algorithm... Good luck with your game!")
            running = False