"""
PROBLEM: Robot Collisions
SOURCE: LeetCode #2751
DIFFICULTY: Hard
DATE: 02-02-2026

--- LOGIC/PATTERN ---
Process robots in positional order (Sorting) and use a Stack to manage active "Right" moving robots
that might be "consumed" by incoming "Left" moving ones.

--- COMPLEXITY ---
Time: O(n logn)
Space: O(n)
"""

class Solution:
    def survivedRobotsHealths(self, positions: List[int], healths: List[int], directions: str) -> List[int]:
        # Create a list of indices and sort them by their positions
        # Trick used when you need to sort one list (like healths or directions) based on the values of a different list (like positions).
        n = len(positions)
        indices = sorted(range(n), key=lambda i: positions[i])
        '''
        The resultant indices list is sorted according to robot positions and thus 
        We can process the robots from left to right, and access their original data (healths and directions)
        '''
        
        stack = []  # Will store indices of robots moving 'R'
        '''
        # We only store the 'R' (Right-moving) robots in the stack because they are the only ones that
        can act as "potential targets" for a collision from the perspective of an 'L' (Left-moving)
        robot as we traverse the line from left to right.

        # A collision will only occur if --> and <--
        Safe cases (all others): --> -->, <-- <--, <-- -->

        # By using a stack for 'R' robots, we can handle cases where
        one strong 'L' robot destroys multiple 'R' robots in a row.
        '''

        for i in indices:
            # Do not append 'L' (Left-moving) robots 
            if directions[i] == 'R':
                stack.append(i)
            else:
                # Robot is moving 'L', check for collisions with 'R' in stack
                # Condition: There is a 'R' (Right-moving) robot in the stack and the current 'L' robot has more than 0 health
                while stack and healths[i] > 0:
                    top = stack[-1]     # First 'R'(Right-moving) robot to collide
                    
                    # Condition 1: 'R' robot beats 'L' robot -> drop 'L' robot
                    if healths[top] > healths[i]:
                        healths[top] -= 1
                        healths[i] = 0

                    # Condition 2: 'L' robot beats 'R' robot -> drop 'R' robot  
                    elif healths[top] < healths[i]:
                        healths[i] -= 1
                        healths[top] = 0
                        stack.pop()

                    # Condition 3: healths are equal -> drop both  
                    else: 
                        healths[i] = 0
                        healths[top] = 0
                        stack.pop()
        
        # Return healths of robots that still have health > 0
        return [h for h in healths if h > 0]