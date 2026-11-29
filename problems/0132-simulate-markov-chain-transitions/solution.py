import numpy as np
def simulate_markov_chain(transition_matrix, initial_state, num_steps):
    num_states = transition_matrix.shape[0]
    ans = [initial_state]
    for i in range(num_steps):    
        ans.append(np.random.choice(num_states, p=transition_matrix[initial_state])) 
        initial_state = ans[-1]
    return ans






    