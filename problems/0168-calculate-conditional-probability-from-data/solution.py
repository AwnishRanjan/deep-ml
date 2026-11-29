def conditional_probability(data, x, y):
    """
    Returns the probability P(Y=y|X=x) from list of (X, Y) pairs.
    Args:
      data: List of (X, Y) tuples
      x: value of X to condition on
      y: value of Y to check
    Returns:
      float: conditional probability, rounded to 4 decimal places
    """
    count_x= 0
    count_y=0
    for i in data:

      if i[0]==x:
        count_x +=1
        if i[1] ==y:
          count_y+=1
    if count_x ==0 or count_y ==0:
      return 0
    
    return count_y/count_x
