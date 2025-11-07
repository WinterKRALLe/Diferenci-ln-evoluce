import numpy as np
import matplotlib.pyplot as plt
from de_algorithms import DifferentialEvolution
from test_functions import sphere, rastrigin, rosenbrock

def run_experiments(n_runs: int = 30):
    test_configs = [
        {"name": "Sphere", "func": sphere, "dim": 10, "bounds": (-5.12, 5.12)},
        {"name": "Sphere", "func": sphere, "dim": 30, "bounds": (-5.12, 5.12)},
        {"name": "Rastrigin", "func": rastrigin, "dim": 10, "bounds": (-5.12, 5.12)},
        {"name": "Rastrigin", "func": rastrigin, "dim": 30, "bounds": (-5.12, 5.12)},
        {"name": "Rosenbrock", "func": rosenbrock, "dim": 10, "bounds": (-5.12, 5.12)},
        {"name": "Rosenbrock", "func": rosenbrock, "dim": 30, "bounds": (-5.12, 5.12)},
    ]
    
    algorithms = [
        {"name": "Rand/1", "method": "rand_1", "F": 0.5, "CR": 0.8},
        {"name": "Best/1", "method": "best_1", "F": 0.5, "CR": 0.8},
        {"name": "jDE", "method": "jDE", "tau1": 0.1, "tau2": 0.1},
    ]
    
    pop_size = 50
    max_iter = 200
    
    results = []
    all_histories = {}
    
    print("=" * 80)
    print("DIFERENCIÁLNÍ EVOLUCE - EXPERIMENTÁLNÍ VYHODNOCENÍ")
    print("=" * 80)
    print(f"Počet běhů: {n_runs}")
    print(f"Velikost populace: {pop_size}")
    print(f"Maximální iterace: {max_iter}")
    print("=" * 80)
    
    for config in test_configs:
        func_name = config["name"]
        func = config["func"]
        dim = config["dim"]
        bounds = [(config["bounds"][0], config["bounds"][1])] * dim
        
        print(f"\n>>> Testovací funkce: {func_name} (D={dim})")
        print("-" * 80)
        
        for algo in algorithms:
            algo_name = algo["name"]
            method_name = algo["method"]
            
            de = DifferentialEvolution(func, bounds, pop_size, max_iter)
            
            fitness_results = []
            histories = []
            
            for run in range(n_runs):
                init_pop = de.initialize_population()
                
                if method_name == "jDE":
                    _, history, final_fitness = de.jDE(
                        init_pop, algo["tau1"], algo["tau2"]
                    )
                else:
                    method = getattr(de, method_name)
                    _, history, final_fitness = method(init_pop, algo["F"], algo["CR"])
                                
                fitness_results.append(final_fitness)
                histories.append(history)
            
            # Statistiky
            best = np.min(fitness_results)
            worst = np.max(fitness_results)
            mean = np.mean(fitness_results)
            median = np.median(fitness_results)
            std = np.std(fitness_results)
            
            results.append({
                "Function": func_name,
                "Algorithm": algo_name,
                "Dimension": dim,
                "Best": best,
                "Worst": worst,
                "Mean": mean,
                "Median": median,
                "Std": std
            })
            
            key = f"{func_name}_D{dim}_{algo_name}"
            all_histories[key] = np.array(histories)
            
            print(f"{algo_name:10s} | Best: {best:.6e} | Worst: {worst:.6e} | "
                  f"Mean: {mean:.6e} | Std: {std:.6e}")
    
    plot_convergence(all_histories, test_configs, algorithms)
    
    print("\n" + "=" * 80)
    print("SOUHRNNÉ STATISTIKY")
    print("=" * 80)
    print(f"{'Funkce':<12} {'Algoritmus':<10} {'Dim':<5} {'Nejlepší':<12} "
          f"{'Nejhorší':<12} {'Průměr':<12} {'Medián':<12} {'Std. dev.':<12}")
    print("-" * 80)
    
    for r in results:
        print(f"{r['Function']:<12} {r['Algorithm']:<10} {r['Dimension']:<5} "
              f"{r['Best']:<12.6e} {r['Worst']:<12.6e} {r['Mean']:<12.6e} "
              f"{r['Median']:<12.6e} {r['Std']:<12.6e}")
    
    print("=" * 80)
    
    return results, all_histories


def plot_convergence(histories, test_configs, algorithms):
    unique_functions = list(set([f"{c['name']}_D{c['dim']}" for c in test_configs]))
    
    n_funcs = len(unique_functions)
    _, axes = plt.subplots(1, n_funcs, figsize=(6*n_funcs, 5))
    if n_funcs == 1:
        axes = [axes]
    
    for idx, func_key in enumerate(unique_functions):
        ax = axes[idx]
        
        for algo in algorithms:
            algo_name = algo["name"]
            key = f"{func_key}_{algo_name}"
            
            if key in histories:
                hist_array = histories[key]
                mean_hist = np.mean(hist_array, axis=0)
                std_hist = np.std(hist_array, axis=0)
                
                iterations = range(len(mean_hist))
                ax.semilogy(iterations, mean_hist, label=algo_name, linewidth=2)
                ax.fill_between(iterations, 
                               mean_hist - std_hist, 
                               mean_hist + std_hist, 
                               alpha=0.2)
        
        ax.set_xlabel('Iterace', fontsize=11)
        ax.set_ylabel('Fitness (log škála)', fontsize=11)
        ax.set_title(f'{func_key}', fontsize=12, fontweight='bold')
        ax.legend(fontsize=10)
        ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('de_convergence_comparison.png', dpi=300, bbox_inches='tight')
    print("\n✓ Graf uložen jako 'de_convergence_comparison.png'")
    plt.show()


if __name__ == "__main__":
    np.random.seed(42)
    results, histories = run_experiments(n_runs=30)