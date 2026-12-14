def value_iteration_step(values: list, transitions: list, rewards: list, gamma: float) -> list[float]:
    """
    Returns one updated floating-point value for every state.
    """
    # Write code here
    new_values: list = []
    for state in range(len(values)):
        action_values = []
        for action in range(len(transitions[state])):
            q_value = 0
            expected_next_value = 0.0
            for prob, next_value in zip(transitions[state][action], values):
                expected_next_value += prob * next_value
        
            q_value = rewards[state][action] + gamma * expected_next_value
            action_values.append(q_value)
        new_values.append(float(max(action_values)))

    return new_values