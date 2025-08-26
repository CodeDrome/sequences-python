import numpy as np


def arithmetic_ntr(first_value: float = 1, 
                   count: int=16, 
                   com_diff: float=1):
    
    """
    Create a sequence where each term is the previous
    term plus a common difference.
    This function uses the n-th term rule to
    calculate each term individually.
    """

    # NumPy array of indexes
    seq = np.arange(0.0, count)

    # calculate values from indexes
    seq = seq * com_diff + first_value

    return seq


def arithmetic_ttotr(first_value: float = 1, 
                     count: int=16, 
                     com_diff: float=1):
    
    """
    Create a sequence where each term is the previous
    term plus a common difference.
    This function uses the term to term rule to
    calculate each term from the previous.
    """

    # NumPy array of zeros
    seq = np.zeros(count)

    seq[0] = first_value

    # calculate values from preceding values
    for i in range(1, count):
        
        seq[i] = seq[i-1] + com_diff

    return seq


def geometric_ntr(first_value: float = 1, 
                  count: int=16, 
                  com_ratio: float=2):

    """    
    Create a sequence where each term is the previous
    term multiplied by a common ratio.
    This function uses the n-th term rule to
    calculate each term individually.
    """

    # NumPy array of indexes
    seq = np.arange(0.0, count)

    # calculate values from indexes
    seq = first_value * (com_ratio**(seq))

    return seq


def geometric_ttotr(first_value: float = 1, 
                    count: int=16, 
                    com_ratio: float=2):

    """    
    Create a sequence where each term is the previous
    term multiplied by a common ratio.
    This function uses the term to term rule to
    calculate each term from the previous.
    """
    
    # NumPy array of zeros
    seq = np.zeros(count)

    seq[0] = first_value

    # calculate values from preceding values
    for i in range(1, count):

        seq[i] = seq[i-1] * com_ratio

    return seq


