def calculate_fibonacci_sequence_up_to_limit(sequence_length_limit: int) -> list[int]:
    """
    Calculate the Fibonacci sequence up to n terms.
    
    Args:
        sequence_length_limit: The number of Fibonacci numbers to generate.
        
    Returns:
        A list containing the Fibonacci sequence up to the specified limit.
    """
    if sequence_length_limit <= 0:
        return []
    
    if sequence_length_limit == 1:
        return [0]
    
    fibonacci_sequence_result = [0, 1]
    
    current_sequence_index = 2
    while current_sequence_index < sequence_length_limit:
        previous_fibonacci_number = fibonacci_sequence_result[current_sequence_index - 1]
        second_previous_fibonacci_number = fibonacci_sequence_result[current_sequence_index - 2]
        next_fibonacci_number = previous_fibonacci_number + second_previous_fibonacci_number
        fibonacci_sequence_result.append(next_fibonacci_number)
        current_sequence_index += 1
    
    return fibonacci_sequence_result


if __name__ == "__main__":
    number_of_terms_to_generate = 10
    resulting_fibonacci_sequence = calculate_fibonacci_sequence_up_to_limit(number_of_terms_to_generate)
    print(f"Fibonacci sequence with {number_of_terms_to_generate} terms: {resulting_fibonacci_sequence}")
