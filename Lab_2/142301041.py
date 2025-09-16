YANTRA_COST = 0
EXIT_COST = 0
TRAP_COST = 99999

class YantraCollector:
    """
    YantraCollector class to solve the yantra collection puzzle with cost-based movement.
    The player must collect all yantras sequentially and reach the exit.
    """
    
    def __init__(self, grid):
        """
        Initializes the game with the provided grid.

        Args:
            grid (list of list of str): The grid representing the puzzle.
        """
        self.grid = grid
        self.n = len(grid)
        self.start = self.find_position('P')
        self.exit = None
        self.yantras = self.find_all_yantras()
        self.revealed_yantra = self.find_position('Y1')
        self.collected_yantras = 0
        self.total_frontier_nodes = 0
        self.total_explored_nodes = 0
        self.total_cost = 0
        self.cost_map = self.initialize_cost_map()
        
    def initialize_cost_map(self):
        """
        Initializes a dictionary mapping each position to its movement cost.
        """
        cost_map = {}
        for i in range(self.n):
            for j in range(self.n):
                cell_value = self.grid[i][j]
                if isinstance(cell_value, int):  
                    cost_map[(i, j)] = cell_value
                elif cell_value == 'P':
                    cost_map[(i, j)] = 0
                elif cell_value.startswith('Y'):  
                    cost_map[(i, j)] = YANTRA_COST
                elif cell_value == 'E':  
                    cost_map[(i, j)] = EXIT_COST
                elif cell_value == 'T':
                    cost_map[(i, j)] = TRAP_COST 
                # Walls ('#') are ignored, no need to assign them a cost.
        return cost_map
    
    def find_position(self, symbol):
        """
        Finds the position of a given symbol in the grid.

        Args:
            symbol (str): The symbol to locate.

        Returns:
            tuple or None: The position of the symbol, or None if not found.
        """
        for i in range(self.n):
            for j in range(self.n):
                if self.grid[i][j] == symbol:
                    return (i, j)
        return None

    def find_all_yantras(self):
        """
        Finds and stores the positions of all yantras in the grid.

        Returns:
            dict: A dictionary mapping yantra numbers to their positions.
        """
        positions = {}
        for i in range(self.n):
            for j in range(self.n):
                if isinstance(self.grid[i][j], str) and self.grid[i][j].startswith('Y'):
                    positions[int(self.grid[i][j][1:])] = (i, j)
                elif self.grid[i][j] == 'E':
                    self.exit = (i, j)
        return positions

    def reveal_next_yantra_or_exit(self):
        """
        Reveals the next yantra in sequence or the exit when all yantras are collected.
        """
        self.collected_yantras += 1
        if self.collected_yantras + 1 in self.yantras:
            self.revealed_yantra = self.yantras[self.collected_yantras + 1]
        elif self.collected_yantras == len(self.yantras):
            self.revealed_yantra = self.exit
        else:
            self.revealed_yantra = None

        return self.revealed_yantra

    def goal_test(self, position):
        """
        Checks if the given position matches the currently revealed yantra or exit.
        """
        if self.collected_yantras<len(self.yantras):
            return position == self.revealed_yantra
            
        return position == self.exit
  

    def get_neighbors(self, position):
        """
        Generates valid neighboring positions for the given position.
        Each move has an associated movement cost, with yantras and exit having a fixed cost.
        """
        direction = [(-1,0),(0,1),(1,0),(0,-1)]
        neighbours = []
        a , b = position 
        for i,j in direction :
            ni , nj = a+i , b+j
            if 0 <= ni < self.n and 0 <= nj < self.n and (self.grid[ni][nj] !='#'):
                neighbours.append((ni,nj))
        return neighbours  

    def sort(self,arr):

        for i in range(len(arr)):
            for j in range(len(arr)-i-1):

                if arr[j][1] > arr[j+1][1] :
                    arr[j] , arr[j+1] = arr[j+1], arr[j]          
         
        return arr
        
        
    def ucs(self):
        """
        Performs Uniform Cost Search (UCS) to find the path to the goal.
        """
        if self.collected_yantras == 0 :
            queue = [(self.start , 0 , [])]
        else :
            queue = [(self.yantras[self.collected_yantras],0,[])]
        explored = []

        while len(queue)!=0 :
            
            queue = self.sort(queue)
            (current , price , path) = queue.pop(0)
            explored.append(current)
            new_path = path + [current]

            if self.goal_test(current):
                return len(queue) , len(explored) , price 
            
            for neighbor in self.get_neighbors(current):
                if neighbor not in explored and neighbor not in [i[0] for i in queue]:
                    queue.append((neighbor,price+self.cost_map[neighbor], new_path))
        
        return None

    def heuristic(self, position):
        """
        Defines a heuristic function to estimate the cost from the current position to the goal-not necessarily admissible.
        """

        # The heuristic is essentially trying to measure how much "better" or "worse" the surrounding area is compared to the current position.
        neighbors = self.get_neighbors(position)
        sum = 0

        for i in neighbors:
            sum+=self.cost_map[i]

        sum = sum-(len(neighbors)*self.cost_map[position])

        return abs(sum//len(neighbors))
         

    def gbfs(self):
        """
        Performs Greedy Best-First Search (GBFS) to find the path to the goal.
        """
        if self.collected_yantras == 0 :
            queue = [(self.start , 0 ,0, [])]
        else :
            queue = [(self.yantras[self.collected_yantras],0,0,[])]
        explored = []

        while len(queue)!=0 :
            
            queue = self.sort(queue)
            (current , price , cost, path) = queue.pop(0)
            explored.append(current)
            new_path = path + [current]

            if self.goal_test(current):
                return len(queue) , len(explored) , cost 
            
            for neighbor in self.get_neighbors(current):
                if neighbor not in explored and neighbor not in [i[0] for i in queue]:
                    queue.append((neighbor,self.heuristic(neighbor), cost+self.cost_map[neighbor] , new_path))
        
        return None

        

    def a_star(self):
        """
        Performs A* Search to find the optimal path to the goal.
        """
        if self.collected_yantras == 0 :
            queue = [(self.start , 0 ,0, [])]
        else :
            queue = [(self.yantras[self.collected_yantras],0,0,[])]
        explored = []
    
        while len(queue)!=0 :
            
            queue = self.sort(queue)
            (current , price ,cost, path) = queue.pop(0)
            explored.append(current)
       
            new_path = path + [current]

            if self.goal_test(current):
                return len(queue) , len(explored) , cost 
            
            for neighbor in self.get_neighbors(current):
                if neighbor not in explored and neighbor not in [i[0] for i in queue]:
                    queue.append((neighbor,self.cost_map[neighbor]+self.heuristic(neighbor),cost+self.cost_map[neighbor], new_path))
        
        return None

    def solve(self, strategy):
        """
        Solves the yantra collection puzzle using the specified strategy.
        """
        path = []
        while self.collected_yantras != len(self.yantras)+1:
            
            if strategy == "ucs":
                if(self.ucs()==None):
                    return None
                fn, en,c = self.ucs()

            elif strategy == "gbfs":
                if(self.gbfs()==None):
                    return None
                fn , en ,c = self.gbfs()

            elif strategy == "a_star" :
                if(self.a_star()==None):
                    return None
                fn , en ,c  = self.a_star()


            self.total_frontier_nodes += fn
            self.total_explored_nodes += en
            self.total_cost+=c

            self.reveal_next_yantra_or_exit()

        
        
        return self.total_frontier_nodes, self.total_explored_nodes,self.total_cost
        

if __name__ == "__main__":
    grid = [
        ['P', 2, '#', 5, 'Y2'],
        ['T', 2, 3, '#', 1],
        [0, 7, 'Y1', 4, 2],
        ['#', 'T', 2, 1, 3],
        [1, 3, 0, 2, 'E']
    ]

    game = YantraCollector(grid)
    strategy ="ucs" or "gbfs" or "a_star" 
    result = game.solve(strategy)
    
    if result:
        total_frontier_nodes, total_explored_nodes, total_cost = result
        print("Total Frontier Nodes:", total_frontier_nodes)
        print("Total Explored Nodes:", total_explored_nodes)
        print("Total Cost:", total_cost)
    else:
        print("No solution found.")
