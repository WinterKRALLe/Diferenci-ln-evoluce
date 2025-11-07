# de_algorithms.py
import numpy as np
from typing import Callable, Tuple, List

class DifferentialEvolution:
    def __init__(self, objective_func: Callable, bounds: List[Tuple[float, float]],
                 pop_size: int = 50, max_iter: int = 200):
        self.func = objective_func
        self.bounds = np.array(bounds)
        self.dim = len(bounds)
        self.pop_size = pop_size
        self.max_iter = max_iter
        self.lower = self.bounds[:, 0]
        self.upper = self.bounds[:, 1]
      
    def initialize_population(self) -> np.ndarray:
        return np.random.uniform(self.lower, self.upper, (self.pop_size, self.dim))
   
    def rand_1(self, population: np.ndarray, F: float, CR: float) -> Tuple[np.ndarray, List[float], float]:
        history = []
        pop = population.copy()
        fitness = np.array([self.func(ind) for ind in pop])
      
        for _ in range(self.max_iter):
            for i in range(self.pop_size):
                indices = [idx for idx in range(self.pop_size) if idx != i]
                r1, r2, r3 = np.random.choice(indices, 3, replace=False)
                mutant = pop[r1] + F * (pop[r2] - pop[r3])
                mutant = np.clip(mutant, self.lower, self.upper)
                
                trial = pop[i].copy()
                j_rand = np.random.randint(self.dim)
                for j in range(self.dim):
                    if np.random.rand() < CR or j == j_rand:
                        trial[j] = mutant[j]
              
                trial_fitness = self.func(trial)
                if trial_fitness < fitness[i]:
                    pop[i] = trial
                    fitness[i] = trial_fitness
          
            history.append(np.min(fitness))
      
        best_idx = np.argmin(fitness)
        return pop[best_idx], history, fitness[best_idx]
   
    def best_1(self, population: np.ndarray, F: float, CR: float) -> Tuple[np.ndarray, List[float], float]:
        history = []
        pop = population.copy()
        fitness = np.array([self.func(ind) for ind in pop])
      
        for _ in range(self.max_iter):
            best_idx = np.argmin(fitness)
            x_best = pop[best_idx]
          
            for i in range(self.pop_size):
                indices = [idx for idx in range(self.pop_size) if idx != i]
                r1, r2 = np.random.choice(indices, 2, replace=False)
                mutant = x_best + F * (pop[r1] - pop[r2])
                mutant = np.clip(mutant, self.lower, self.upper)
                
                trial = pop[i].copy()
                j_rand = np.random.randint(self.dim)
                for j in range(self.dim):
                    if np.random.rand() < CR or j == j_rand:
                        trial[j] = mutant[j]
              
                trial_fitness = self.func(trial)
                if trial_fitness < fitness[i]:
                    pop[i] = trial
                    fitness[i] = trial_fitness
          
            history.append(np.min(fitness))
      
        best_idx = np.argmin(fitness)
        return pop[best_idx], history, fitness[best_idx]
   
    def jDE(self, population: np.ndarray, tau1: float = 0.1, tau2: float = 0.1,
            F_init: float = 0.5, CR_init: float = 0.9) -> Tuple[np.ndarray, List[float], float]:
        history = []
        pop = population.copy()
        fitness = np.array([self.func(ind) for ind in pop])
      
        F_values = np.full(self.pop_size, F_init)
        CR_values = np.full(self.pop_size, CR_init)
      
        for _ in range(self.max_iter):
            for i in range(self.pop_size):
                if np.random.rand() < tau1:
                    F_values[i] = 0.1 + 0.8 * np.random.rand()
                if np.random.rand() < tau2:
                    CR_values[i] = np.random.rand()
              
                F_i = F_values[i]
                CR_i = CR_values[i]
              
                indices = [idx for idx in range(self.pop_size) if idx != i]
                r1, r2, r3 = np.random.choice(indices, 3, replace=False)
                mutant = pop[r1] + F_i * (pop[r2] - pop[r3])
                mutant = np.clip(mutant, self.lower, self.upper)
                
                trial = pop[i].copy()
                j_rand = np.random.randint(self.dim)
                for j in range(self.dim):
                    if np.random.rand() < CR_i or j == j_rand:
                        trial[j] = mutant[j]
              
                trial_fitness = self.func(trial)
                if trial_fitness < fitness[i]:
                    pop[i] = trial
                    fitness[i] = trial_fitness
          
            history.append(np.min(fitness))
      
        best_idx = np.argmin(fitness)
        return pop[best_idx], history, fitness[best_idx]