def calculate_fibonacci_sequence_up_to_limit(maximum_sequence_length: int) -> list[int]:
    """
    Calculate the Fibonacci sequence up to n elements.
    
    Args:
        maximum_sequence_length: The number of Fibonacci numbers to generate.
        
    Returns:
        A list containing the Fibonacci sequence up to the specified length.
    """
    if maximum_sequence_length <= 0:
        return []
    
    if maximum_sequence_length == 1:
        return [0]
    
    fibonacci_sequence_result = [0, 1]
    
    current_sequence_index = 2
    while current_sequence_index < maximum_sequence_length:
        previous_fibonacci_number = fibonacci_sequence_result[current_sequence_index - 1]
        second_previous_fibonacci_number = fibonacci_sequence_result[current_sequence_index - 2]
        next_fibonacci_number = previous_fibonacci_number + second_previous_fibonacci_number
        fibonacci_sequence_result.append(next_fibonacci_number)
        current_sequence_index += 1
    
    return fibonacci_sequence_result
