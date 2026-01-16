#Kent Tran, Matthew Trinh
#September 30, 2025
#Yahtzee: A dice game where players roll three dice and score based on the outcome.

from die import Die

class Player:
  
  def __init__(self):
    """
    Initializes player with three dices and zero points
    """
    self._dice = [Die(), Die(), Die()]
    self._dice.sort
    self._points = 0

  @property
  def points(self):
    """
    Returns the player's points
    """
    return self._points

  def roll_dice(self):
    """
    Rolls all three dice and sorts them
    """
    for die in self._dice:
      die.roll()
    self._dice.sort()

  def has_pair(self):
    """
    Chekcs if the player has a pair and adds 1 point if true
    """
    if self._dice[0] == self._dice[1] or self._dice[1] == self._dice[2]:
      self._points += 1
      return True
    return False

  def has_three_of_a_kind(self):
    """
    Checks if the player has three of a kind and adds 3 points if true
    """
    if self._dice[0] == self._dice[1] and self._dice[1] == self._dice[2]:
      self._points += 3
      return True

  def has_series(self):
    """
    Checks if the dice forms a sequence and adds 2 points if true
    Ex. (1, 2, 3), (2, 3, 4), (3, 4, 5), (4, 5, 6)
    """
    if (self._dice[1] - self._dice[0] == 1 and
        self._dice[2] - self._dice[1] == 1):
        self._points += 2
        return True
    return False

  def __str__(self):
    """
    Return string repsentation of all dice values
    """
    return ("D1=" + str(self._dice[0]) + " D2=" + str(self._dice[1]) + " D3=" + str(self._dice[2]))