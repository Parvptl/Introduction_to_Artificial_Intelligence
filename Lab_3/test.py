import random
from adversary import AdversaryMove, NoviceMove

class YantraCollector:
    def __init__(self, p1_pos, p2_pos, goal_pos,grid_size,player1_strategy):
        """
        Initializes the game with the starting positions of Player 1, Player 2, and the goal position.
       

        Parameters:
        - p1_pos (tuple): (row, col) position of Player 1.
        - p2_pos (tuple): (row, col) position of Player 2.
        - goal_pos (tuple): (row, col) position of the goal.

        Returns:
        - None
        """
        self.p1_pos = p1_pos  
        self.p2_pos = p2_pos
        self.goal_pos = goal_pos
        self.grid_size = grid_size
        self.p1_strat = player1_strategy  # Strategy for Player 1 (random/minimax/minimax_vanilla)
        self.is_p1_turn = True  # Track whose turn it is
        self.path=[] # Store movement path for reference

    def is_valid(self, pos):
        """
        Checks if a position is within the game grid boundaries.

        Parameters:
        - pos (tuple): (row, col) position to check.

        Returns:
        - bool: True if position is valid, False otherwise.
        """
        # Check if position lies within the grid boundaries
        return pos[0]<self.grid_size and pos[0]>=0 and pos[1]<self.grid_size and pos[1]>=0

    def move_player(self, player, direction):
        """
        Moves the given player in the specified direction. 
        ENSURE THAT THE PLAYER MAKES A MOVE THAT IS "VALID", i.e., IT IS MOVING TO A POSITION INSIDE THE GRID

        Parameters:
        - player (int): 1 for Player 1, 2 for Player 2.
        - direction (str): One of ['N', 'S', 'E', 'W'] indicating the movement direction.

        Returns:
        - None
        """
        # Move the specified player in the given direction if the move is valid
        move_offsets = {'N': (0, 1), 'S': (0, -1), 'E': (1, 0), 'W': (-1, 0)}
        
        if player == 1:
            new_pos = (self.p1_pos[0] + move_offsets[direction][0], self.p1_pos[1] + move_offsets[direction][1])
            if self.is_valid(new_pos):
                self.p1_pos = new_pos
        else:
            new_pos = (self.p2_pos[0] + move_offsets[direction][0], self.p2_pos[1] + move_offsets[direction][1])
            if self.is_valid(new_pos):
                self.p2_pos = new_pos

    def utility(self, pos1 , pos2):
        """
        Computes a utility score based on the player's distance to the goal vs the opponent's distance to the goal.

        Parameters:
        - pos (tuple): The position to evaluate.

        Returns:
        - int: The utility value (lower values are better for the player).
        """
        # Calculate utility score based on distance to goal for both players
        dist_to_goal = abs(pos1[0] - self.goal_pos[0]) + abs(pos1[1] - self.goal_pos[1])
        opponent_dist_to_goal = abs(pos2[0] - self.goal_pos[0]) + abs(pos2[1] - self.goal_pos[1])
        return 7*dist_to_goal - opponent_dist_to_goal


    def best_player_move(self, pos,opp_pos):
        """
        Determines the best move for Player 1 as per the current strategy for Player 1 (stored in self.p1_strat)

        Parameters:
        - pos (tuple): The current position of the player.
        - depth (int): Search depth for minimax.

        Returns:
        - str: The best move direction ('N', 'S', 'E', 'W').
        """
        # Determines the best move for Player 1 based on the chosen strategy (random/minimax/minimax_vanilla)
        move_offsets = {'N': (0, 1), 'S': (0, -1), 'E': (1, 0), 'W': (-1, 0)}
        move = None
        strategy = self.p1_strat

        if strategy=="random":
            move = self.random_move(pos)

        elif strategy == "minimax":
            # Minimax strategy for best possible move
            max_eval = float('inf')
            for best_move, offset in move_offsets.items():
                new_pos = (pos[0] + offset[0], pos[1] + offset[1])
                if(self.is_valid(new_pos)):
                    new_opp_pos = (opp_pos[0] + offset[0], opp_pos[1] + offset[1])

                    if(self.is_valid(new_opp_pos)):
                        val = self.minimax(new_pos,new_opp_pos,10,False)
                    else:
                        val = self.minimax(new_pos,opp_pos,10,False)
                    
                    if(val<max_eval):
                        max_eval = val
                        move = best_move

        else: # Vanilla Minimax strategy
            max_eval = float('inf')
            for best_move, offset in move_offsets.items():
                new_pos = (pos[0] + offset[0], pos[1] + offset[1])
                if(self.is_valid(new_pos)):

                    new_opp_pos = (opp_pos[0] + offset[0], opp_pos[1] + offset[1])

                    if(self.is_valid(new_opp_pos)):
                        val = self.minimax_vanilla(new_pos,new_opp_pos,8,False)
                    else:
                        val = self.minimax_vanilla(new_pos,opp_pos,8,False)
                    
                    if(val<max_eval):
                        max_eval = val
                        move = best_move
            
        
        return move
    
    

    def random_move(self, pos):
        """
        Chooses a random valid move.
        Parameters:
        - pos (tuple): The current position.

        Returns:
        - str: A random move direction ('N', 'S', 'E', 'W').
        """
        # Select a random valid move for the player
        move_offsets = {'N': (0, 1), 'S': (0, -1), 'E': (1, 0), 'W': (-1, 0)}

        move , offset = random.choice(list(move_offsets.items()))
        new_pos = (pos[0] + offset[0], pos[1] + offset[1])

        # Retry until a valid move is found
        while(not self.is_valid(new_pos)):
            move , offset = random.choice(list(move_offsets.items()))
            new_pos = (pos[0] + offset[0], pos[1] + offset[1])

        return move
    
    def minimax_vanilla(self, pos,opp_pos, depth, max_turn=True):
        """
        Determines the best move using the vanilla Minimax algorithm (without alpha-beta pruning).

        Parameters:
        - pos (tuple): The current position of the player.
        - depth (int): Search depth for minimax.
        - max_turn (bool): True if maximizing Player 1, False for minimizing Player 2.

        Returns:
        - int: The minimax score if called recursively.
        """    
        # Vanilla Minimax algorithm for optimal decision-making without alpha-beta pruning    
        if( self.goal_pos==pos or opp_pos==self.goal_pos or depth == 0):
            return self.utility(pos,opp_pos) 

        if max_turn:
            move_offsets = {'N': (0, 1), 'S': (0, -1), 'E': (1, 0), 'W': (-1, 0)} # possible directions.
            max_eval = float('inf')
            
            for move, offset in move_offsets.items():
                new_pos = (pos[0] + offset[0], pos[1] + offset[1])
                if(self.is_valid(new_pos)):
                    new_opp_pos = (opp_pos[0] + offset[0], opp_pos[1] + offset[1])
                    if(self.is_valid(new_opp_pos)):
                        val=self.minimax_vanilla(new_pos,new_opp_pos,depth-1, not max_turn)
                    else:
                        val=self.minimax_vanilla(new_pos,opp_pos,depth-1, not max_turn)

                    max_eval = min(max_eval , val)

                                        
            return max_eval
        
        else:

            move_offsets = {'N': (0, 1), 'S': (0, -1), 'E': (1, 0), 'W': (-1, 0)} # possible directions.
            min_eval = float('-inf')
            
            for move, offset in move_offsets.items():
                new_pos = (pos[0] + offset[0], pos[1] + offset[1])
                if(self.is_valid(new_pos)):
                    new_opp_pos = (opp_pos[0] + offset[0], opp_pos[1] + offset[1])
                    if(self.is_valid(new_opp_pos)):
                        val=self.minimax_vanilla(new_pos,new_opp_pos,depth-1, not max_turn)
                    else:
                        val=self.minimax_vanilla(new_pos,opp_pos,depth-1, not max_turn)

                    min_eval = max(min_eval , val)
                                        
            return min_eval 
        

    def minimax(self, pos, opp_pos,depth, alpha=float('-inf'), beta=float('inf'), max_turn=True):
        """
        Implements the minimax algorithm with alpha-beta pruning to determine the best move.

        Parameters:
        - pos (tuple): The current position.
        - depth (int): Depth remaining in search.
        - alpha (float): Alpha value for pruning.
        - beta (float): Beta value for pruning.
        - max_turn (bool): True if maximizing Player 1, False for minimizing Player 2.

        Returns:
        - int: The minimax score.
        """
        # Minimax algorithm with alpha-beta pruning for improved efficiency
        if(pos == self.goal_pos or opp_pos==self.goal_pos or depth == 0):
            return self.utility(pos,opp_pos)

        if max_turn:
            move_offsets = {'N': (0, 1), 'S': (0, -1), 'E': (1, 0), 'W': (-1, 0)} # possible directions.
            max_eval = float('inf') # max_eval and beta are positive infinity as we need to minimize both  
            beta = float('inf') # beacuse minimum utility value is best for maximizing player
            for move, offset in move_offsets.items():
                new_pos = (pos[0] + offset[0], pos[1] + offset[1])
                if(self.is_valid(new_pos)): #checking if new_pos is valid or not
                    new_opp_pos = (opp_pos[0] + offset[0], opp_pos[1] + offset[1])
                    #calculating utility on the basis of validity of opponent's move
                    if(self.is_valid(new_opp_pos)):
                        val=self.minimax( new_pos,new_opp_pos,depth-1,alpha,beta, not max_turn)
                    else:
                        val=self.minimax(new_pos,opp_pos,depth-1,alpha,beta, not max_turn)

                    
                    max_eval = min(max_eval , val) # choosing best possible move as maximizing player  wants to minimize uitlity
                    beta = min(beta ,max_eval) 
                    #pruning the branch
                    if(beta<=alpha):
                        break 
            return max_eval 
        
        else:
            move_offsets = {'N': (0, 1), 'S': (0, -1), 'E': (1, 0), 'W': (-1, 0)} # possible directions.
            min_eval = float('-inf') # min_eval and alpha are negative infinity as we need to maximize both 
            alpha = float('-inf')  # beacuse maximum utility value is best for minimizing player
            for move, offset in move_offsets.items():
                new_pos = (pos[0] + offset[0], pos[1] + offset[1])
                if(self.is_valid(new_pos)): #checking if new_pos is valid or not
                    new_opp_pos = (opp_pos[0] + offset[0], opp_pos[1] + offset[1])
                    #calculating utility on the basis of validity of opponent's move
                    if(self.is_valid(new_opp_pos)):
                        val=self.minimax(new_pos,new_opp_pos,depth-1,alpha,beta, not max_turn)
                    else:
                        val=self.minimax(new_pos,opp_pos,depth-1,alpha,beta, not max_turn)

                    min_eval = max(min_eval , val) #choosing best possible move as minimizing players wants to maximize utility and alpha
                    #pruning the branch
                    alpha = max(alpha, min_eval)
                    if(beta<=alpha):
                        break                    
            return min_eval


    def play_game(self):
        """
        Runs the game loop until a player reaches the goal or a draw occurs.

        Returns:
        - str: "P1" if Player 1 wins, "P2" if Player 2 wins, or "draw" if there's no winner.
        """
        seen_positions = set()
        while True:
            state = (self.p1_pos, self.p2_pos)
            if self.p1_pos == self.p2_pos:
                return "draw"
            if state in seen_positions:
                return "draw"
            seen_positions.add(state)

            if self.is_p1_turn:
                best_move = self.best_player_move(self.p1_pos,self.p2_pos)
                self.move_player(1, best_move)
                self.move_player(2, best_move)  # P2 mimics P1

            else:
                best_move = AdversaryMove(self.p2_pos, self)
                self.move_player(2, best_move)
                self.move_player(1, best_move)  # P1 mimics P2
  
            if self.p1_pos == self.goal_pos:
                return "P1"
            
            elif self.p2_pos == self.goal_pos:
                return "P2"
            
            self.is_p1_turn = not self.is_p1_turn
        

    def play_game_novice(self):
        """
        Runs the game loop where Player 2 follows a novice strategy (always moving East if possible).

        Returns:
        - str: "P1" if Player 1 wins, "P2" if Player 2 wins, or "draw" if there's no winner.
        """
        seen_positions = set()
        while True:
            state = (self.p1_pos, self.p2_pos)
            if self.p1_pos == self.p2_pos:
                return "draw"
            if state in seen_positions:
                return "draw"
            seen_positions.add(state)

            if self.is_p1_turn:
                best_move = self.best_player_move(self.p1_pos,self.p2_pos)
                self.move_player(1, best_move)
                self.move_player(2, best_move)  # P2 mimics P1
            else:
                best_move = NoviceMove(self.p2_pos,self)  # Using NoviceMove
                self.move_player(2, best_move)
                self.move_player(1, best_move)  # P1 mimics P2
                    
            if self.p1_pos == self.goal_pos:
                return "P1"
            
            elif self.p2_pos == self.goal_pos:
                return "P2"
            
            self.is_p1_turn = not self.is_p1_turn  

