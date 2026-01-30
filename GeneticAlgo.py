import random
chromosomes = ["010101", "110001", "000101", "101100"]

for i in range(10):
    
    decimal_values = []
    for x in chromosomes:
        y = int(x, 2)
        decimal_values.append(y)
    
    print(decimal_values)
    print(decimal_values)
    


    fitness_values = []
    for x in decimal_values:
        raw_fitness = (x / 63) * 2 - 1
        fitness_percentage = (raw_fitness + 1)*50
        fitness_values.append(fitness_percentage)
    
    #print(fitness_values)
    
    best_fitness = max(fitness_values)
    best_index = fitness_values.index(best_fitness)
    best_chromosome = chromosomes[best_index]
    print(f"Best Chromosome: {best_chromosome}")
    
    selection_probs = []
    for x in fitness_values:
        y = x / sum(fitness_values)
        selection_probs.append(y)
    
    #print(selection_probs)
    selected_parents = random.choices(chromosomes, selection_probs, k=2)
    parent1, parent2 = selected_parents
    #print(selected_parents)
    
    crossover_point = random.randint(1, len(parent1) - 1)
    child1 = parent1[:crossover_point] + parent2[crossover_point:]
    child2 = parent2[:crossover_point] + parent1[crossover_point:]
    
    crossover_points = sorted(random.sample(range(1, len(parent1) -1), 2))
    #print(crossover_points)
    point1, point2 = crossover_points
    child1 = parent1[:point1] + parent2[point1:point2] + parent1[point2:]
    child2 = parent2[:point1] + parent1[point1:point2] + parent2[point2:]
    
    mutation_rate = 0.6
    #print(child1, child2)
    def mutate(c):
        c_list = list(c)
        for i in range(len(c_list)):
            if random.random() < mutation_rate:
                if c_list[i] == '1':
                    c_list[i] = '0'
                else:
                    c_list[i] = '1'
        return ''.join(c_list)            
    
    child1 = mutate(child1)
    child2 = mutate(child2)
    #print(child1, child2)
    
    c_w_fitness = list(zip(chromosomes, fitness_values))
    c_w_fitness.sort(key=lambda x: x[1], reverse=True)
    sorted_chromosomes = []
    for x,y in c_w_fitness:
        sorted_chromosomes.append(x)
    
    chromosomes = sorted_chromosomes[:-2] + [child1, child2]