from collections import defaultdict
import heapq 

#CSE23746
class TrieNode:
    def __init__(self):
        # Initialize an array of 26 elements for 'a' to 'z'
        self.children = [None] * 26
        self.last = False

    def get_index(self, char):
        # Helper function to map character to index (0-25)
        return ord(char.lower()) - ord('a')


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def formTrie(self, keys):
        for key in keys:
            self.insert(key)

    def insert(self, key):
        node = self.root

        for char in key:
            if char.isalpha():  # Ensure valid index usage for 'a' to 'z'
                index = node.get_index(char)

                if not node.children[index]:
                    node.children[index] = TrieNode()
                
                node = node.children[index]

        node.last = True

    def suggestionsRec(self, node, word):
        if node.last:
            print(word)  # Display the completed word

        for i in range(26):
            if node.children[i]:
                # Continue recursion with the next character
                self.suggestionsRec(node.children[i], word + chr(i + ord('a')))

    def printAutoSuggestions(self, key):
        node = self.root

        # Traverse the trie up to the end of the key
        for char in key:
            if char.isalpha():
                index = node.get_index(char)

                if not node.children[index]:
                    return 0  # No match for the prefix
            
                node = node.children[index]

        # Check if any further suggestions exist
        if not any(node.children):
            return -1  # Prefix is a word, but no more suggestions

        # Provide suggestions based on the prefix
        self.suggestionsRec(node, key)
        return 1


# Driver Code

# Titles or genres for the autocomplete functionality
keys = [
    "Stranger Things", "Breaking Bad", "Better Call Saul", 
    "Black Mirror", "Bridgerton", "Batman Begins", 
    "Avengers", "Avatar", "Action", "Adventure", "Animation"
]
print("user searches for titles starting with 'Br'")
key = "Br"

# Create a Trie object and populate it with the titles
t = Trie()
t.formTrie(keys)

# Autocomplete suggestions
comp = t.printAutoSuggestions(key)

# Output the result based on the search
if comp == -1:
    print("No other titles found with this prefix\n")
elif comp == 0:
    print("No title or genre found with this prefix\n")
print()
print()
#CSE23749

class PriorityQueue:
    def __init__(self):
        self.elements = []  # O(1)

    def put(self, item, priority):
        # O(log n) where n is the number of elements in the priority queue
        self.elements.append((priority, item))  
        self.bubble_up(len(self.elements) - 1) 

    def bubble_up(self, index):
        # O(log n)
        parent_index = (index - 1) // 2
        if index > 0 and self.elements[index][0] > self.elements[parent_index][0]: 
            self.elements[index], self.elements[parent_index] = self.elements[parent_index], self.elements[index]
            self.bubble_up(parent_index)

    def get(self):
        # O(log n)
        if not self.elements:
            return None
        self.elements[0], self.elements[-1] = self.elements[-1], self.elements[0]  
        item = self.elements.pop()
        self.bubble_down(0)
        return item[1]

    def bubble_down(self, index):
        # O(log n)
        left_child_index = 2 * index + 1
        right_child_index = 2 * index + 2  
        largest = index  

        # Check if left child exists and is greater than current largest
        if left_child_index < len(self.elements) and self.elements[left_child_index][0] > self.elements[largest][0]: 
            largest = left_child_index  

        # Check if right child exists and is greater than current largest
        if right_child_index < len(self.elements) and self.elements[right_child_index][0] > self.elements[largest][0]:  
            largest = right_child_index 

        # If largest is not the current index, swap and continue bubbling down
        if largest != index:  # O(1)
            self.elements[index], self.elements[largest] = self.elements[largest], self.elements[index] 
            self.bubble_down(largest)

    def is_empty(self):
        # O(1)
        return len(self.elements) == 0


#CSE23759
class AVLNode:
    def __init__(self, key, value):
        self.key = key  # (average_rating, movie_name)
        self.value = value  # movie_name
        self.height = 1
        self.left = None
        self.right = None

class AVLTree:
    def __init__(self):
        self.root = None

    def insert(self, root, key, value):
        if not root:
            return AVLNode(key, value)
        elif key < root.key:
            root.left = self.insert(root.left, key, value)
        else:
            root.right = self.insert(root.right, key, value)

        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))

        balance = self.get_balance(root)
        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)
        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)
        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)
        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def left_rotate(self, z):
        y = z.right
        T2 = y.left
        y.left = z
        z.right = T2
        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        return y

    def right_rotate(self, z):
        y = z.left
        T3 = y.right
        y.right = z
        z.left = T3
        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        return y

    def get_height(self, root):
        if not root:
            return 0
        return root.height

    def get_balance(self, root):
        if not root:
            return 0
        return self.get_height(root.left) - self.get_height(root.right)

    def get_in_order(self, root, result):
        if not root:
            return
        self.get_in_order(root.left, result)
        result.append((root.key[1], root.key[0]))  # (movie_name, average_rating)
        self.get_in_order(root.right, result)

    def get_reverse_order(self, root, result):
        if not root:
            return
        self.get_reverse_order(root.right, result)
        result.append((root.key[1], root.key[0]))  # (movie_name, average_rating)
        self.get_reverse_order(root.left, result)

class MovieRatings:
    def __init__(self):
        self.ratings = defaultdict(lambda: [0, 0])  # {movie: [total_rating, count]}
        self.avl_tree = AVLTree()

    def add_rating(self, movie, rating):
        total, count = self.ratings[movie]
        self.ratings[movie] = [total + rating, count + 1]
        avg_rating = (total + rating) / (count + 1)
        self.avl_tree.root = self.avl_tree.insert(self.avl_tree.root, (avg_rating, movie), movie)

    def get_movies_in_order(self):
        result = []
        self.avl_tree.get_in_order(self.avl_tree.root, result)
        return result

    def get_movies_in_reverse_order(self):
        result = []
        self.avl_tree.get_reverse_order(self.avl_tree.root, result)
        return result

    def get_movies_with_rating(self, target_rating):
        result = []
        self.avl_tree.get_in_order(self.avl_tree.root, result)
        return [movie for movie, rating in result if rating == target_rating]

#CSE23710

class SegmentTreeNode:
    def __init__(self, start, end):
        self.start = start  # Start of the time period
        self.end = end      # End of the time period
        self.total_watch_time = 0  # Total watch time for this period
        self.content_watch_time = {}  # hashmap to track movies and their watch times
        self.content_views={} # hashmap to track movies adn their views 
        self.left = None    # Left child
        self.right = None   # Right child

class SegmentTree:
    def __init__(self,time_period):
        self.root = self.build(0, time_period) # Build for time periods from 0 to 24 (e.g., hours)

#Builds a tree with nodes ,each representing a range of time and the length of range is divided by 2 as child nodes are formed.
    def build(self, start, end):
        if start > end:
            return None
        node = SegmentTreeNode(start, end)
        if start == end:
            return node
        mid = (start + end) // 2
        node.left = self.build(start, mid)
        node.right = self.build(mid + 1, end)
        return node
    
#Update (node, time, watch_time, movie_id): Inserts the movie_id and watch_time for a user in a node equivalent to the time.
    def update(self, node, time, watch_time, content_id):
        if watch_time > 60:
            return 

        if node.start == node.end:
            node.total_watch_time += watch_time
            node.content_watch_time[content_id] = node.content_watch_time.get(content_id, 0) + watch_time
            node.content_views[content_id] = node.content_views.get(content_id, 0) + 1
            return
        
        # Partial overlap: update both children
        else:
            mid = (node.start + node.end)//2
            if time <= mid:
                self.update(node.left, time, watch_time, content_id)
            else:
                self.update(node.right, time, watch_time, content_id)
        
        # Update total watch time for the current node
        node.total_watch_time = (node.left.total_watch_time if node.left else 0) + \
            (node.right.total_watch_time if node.right else 0)

        # Combine content watch times
        node.content_watch_time = {}
        node.content_views={}

        if node.left:
            for cid, views in node.left.content_views.items():
                node.content_views[cid] = node.content_views.get(cid, 0) + views
            for content_id,time in node.left.content_watch_time.items():
                node.content_watch_time[content_id] = node.content_watch_time.get(content_id, 0) + time

        if node.right:
            for cid, views in node.right.content_views.items():
                node.content_views[cid] = node.content_views.get(cid, 0) + views
            for content_id,time in node.right.content_watch_time.items():
                node.content_watch_time[content_id] = node.content_watch_time.get(content_id, 0) + time

    def time_query(self, node, time_period_start, time_period_end):
        if node is None or node.start > time_period_end or node.end < time_period_start:
            return 0, {}  # Base case for non-overlapping segments
        if node.start >= time_period_start and node.end <= time_period_end:
            return node.total_watch_time, node.content_watch_time  # Current segment fully within range
        
        left_time, left_contents = self.time_query(node.left, time_period_start, time_period_end)
        right_time, right_contents = self.time_query(node.right, time_period_start, time_period_end)
        
        # Combine results
        combined_contents = left_contents.copy()
        for cid, time in right_contents.items():
            combined_contents[cid] = combined_contents.get(cid, 0) + time
        
        return (left_time + right_time), combined_contents  # Return total watch time and content dictionary

    def get_trending_content(self, node, threshold):
        if node is None:
            return {}
        
        # Collect trending content based on a watch time threshold
        trending_content = {}
        
        if node.total_watch_time >= threshold:
            for cid, time in node.content_watch_time.items():
                if time >= threshold:
                    trending_content[cid] = time
        
        return trending_content
    
    #Gives popular content based on views by analysing all the users
    @staticmethod
    def popular_content(users, top_n):
        tot_views = {}
        for user in users:
            for cid, view in user.seg_tree.root.content_views.items():
                tot_views[cid] = tot_views.get(cid, 0) + view

        sorted_views = sorted(tot_views.items(), key=lambda kv: (kv[1], kv[0]), reverse=True)
        popular = []
        for i in range(min(top_n, len(sorted_views))):
            popular.append(sorted_views[i])

        return popular


#CSE23750

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)  # {node: [(neighbor, weight)]}
        self.visited = set()

    def add_node(self, node):
        """ Add a new node to the graph """
        if node not in self.graph:
            self.graph[node] = []

    def add_edge(self, node1, node2, weight=1):
        """ Add an edge between node1 and node2 with a weight """
        if node1 in self.graph and node2 in self.graph:
            self.graph[node1].append((node2, weight))
            self.graph[node2].append((node1, weight))  # Since it's undirected
        else:
            print(f"One or both nodes {node1}, {node2} do not exist.")

    def get_similar_movies(self, movie):
        """ Retrieve adjacent movies (similar movies) to the given movie node """
        if movie in self.graph:
            return [neighbor for neighbor, _ in self.graph[movie]]
        else:
            return []

    def display_graph(self):
        """ Display the graph structure with weights """
        for node, edges in self.graph.items():
            edge_str = ", ".join([f"{neighbor} (weight={weight})" for neighbor, weight in edges])
            print(f"{node}: {edge_str}")


    

    def bfs(self, start_node):
        visited = set([start_node])
        result = []
        pq = []  # This will act as our max-priority queue (simulated via negative weights)

    # Initially, we add all neighbors of the start_node to the queue
        for neighbor, weight in self.graph[start_node]:
            heapq.heappush(pq, (-weight, neighbor))  # Use negative weight to simulate max-priority

        while pq:
        # Pop the movie with the highest similarity (largest weight)
            neg_weight, node = heapq.heappop(pq)
            result.append(node)
            visited.add(node)
        # Add its neighbors to the queue, if not visited
            for neighbor, weight in self.graph[node]:
                if neighbor not in visited:
                    heapq.heappush(pq, (-weight, neighbor))  # Again, push negative weight

        return result



    def topological_sort_util(self, node, visited, stack):
        """ Helper for Topological Sort """
        visited.add(node)
        for neighbor, _ in self.graph[node]:
            if neighbor not in visited:
                self.topological_sort_util(neighbor, visited, stack)
        stack.insert(0, node)

    def topological_sort(self):
        """ Perform Topological Sort (for directed graphs only) """
        visited = set()
        stack = []
        for node in self.graph:
            if node not in visited:
                self.topological_sort_util(node, visited, stack)
        return stack

# Now let's update the user recommendations to leverage these ADTs

class User:
    def __init__(self, name, movie_graph, movie_ratings):
        self.name = name
        self.watch_history = []  # Store tuples of (movie, watch_time)
        self.movie_graph = movie_graph
        self.movie_ratings = movie_ratings
        self.seg_tree = SegmentTree(24)

    def watch_movie(self, movie, hour, watch_time):
        """ Watch a movie and give it a rating """
        self.seg_tree.update(self.seg_tree.root, hour, watch_time, movie)
        for i in range(len(self.watch_history)):
            if self.watch_history[i][0] == movie:
                self.watch_history[i][1] += watch_time  # The watch_time of a movie is updated
                print(f"{self.name} watched {movie} for {watch_time} minutes")
                return
        self.watch_history.append([movie, watch_time])  # Store movie with watch_time
        print(f"{self.name} watched {movie} for {watch_time} minutes")

    def give_rating(self, movie, rating):
        self.movie_ratings.add_rating(movie, rating)

    def get_watch_history(self):
        """ Get the list of movies watched with their ratings """
        return self.watch_history

    def recommendations(self, max_recommendations=5, strategy="similarity"):
        watched = self.get_watch_history()
        recommendations = set()
        seen = set(movie for movie, _ in watched)  # Movies already seen

        if strategy == "similarity":
            pq = PriorityQueue()
            similarity_counts = {}

            # For each watched movie, get similar movies
            for movie, rating in watched:
                similar_movies = self.movie_graph.get_similar_movies(movie)
                for m in similar_movies:
                    if m not in seen:
                        # Weight the similarity score by the user's rating of the movie
                        similarity_counts[m] = similarity_counts.get(m, 0) + rating

            # Add the movie and its weighted similarity count to the priority queue
            for movie, score in similarity_counts.items():
                pq.put(movie, score)  # Use the weighted score as priority

            # Get the top recommendations
            while not pq.is_empty() and len(recommendations) < max_recommendations:
                recommendations.add(pq.get())

        elif strategy == "bfs":
            # Get recommendations by BFS traversal starting from the most recently watched movie
            last_watched = watched[-1][0] if watched else None
            if last_watched:
                all_movies = self.movie_graph.bfs(last_watched)
                recommendations = set(all_movies) - seen
                recommendations = set(list(recommendations)[:max_recommendations])


        return recommendations

# Example Usage
movie_graph = Graph()

# Add movies as nodes
movies = [f"Movie{i}" for i in range(1, 16)]
for movie in movies:
    movie_graph.add_node(movie)

# Add edges for similar movies with weights (similarity scores)
movie_similarities = [
    ("Movie1", "Movie2", 0.8), ("Movie2", "Movie3", 0.9), ("Movie3", "Movie4", 0.7),
    ("Movie4", "Movie5", 0.6), ("Movie6", "Movie7", 0.85), ("Movie8", "Movie9", 0.75),
    ("Movie10", "Movie11", 0.9), ("Movie12", "Movie13", 0.8), ("Movie14", "Movie15", 0.7)
]

# Add movie similarity connections with weights
for movie1, movie2, similarity in movie_similarities:
    movie_graph.add_edge(movie1, movie2, similarity)

# Create MovieRatings instance
movie_ratings = MovieRatings()

users=[]
# Create Users
user1 = User("User1", movie_graph, movie_ratings)
users.append(user1)
user2 = User("User2", movie_graph, movie_ratings)
users.append(user2)

# User1 watches some movies with ratings
user1.watch_movie("Movie1", 5, 60)  # User1 watches Movie1 for 60 minutes in the 5th time slot
user1.watch_movie("Movie2", 3, 20) 
user1.watch_movie("Movie1", 6, 60)
user1.give_rating("Movie1", 3)
user1.give_rating("Movie2", 4)
# User2 watches some movies with ratings
user2.watch_movie("Movie3", 4, 45)  
user2.give_rating("Movie3", 4)
user2.watch_movie("Movie1", 10, 45)
user2.watch_movie("Movie3", 10, 15)
print()
print()
# Get Recommendations
recommended_movies = user1.recommendations(strategy="bfs")
print("BFS-based Recommendations for User1:", recommended_movies)
recommended_movies = user2.recommendations(strategy="bfs")
print("BFS-based Recommendations for User2:", recommended_movies)
print()


# Get movies sorted by rating
print("Movies sorted by average rating (ascending):", movie_ratings.get_movies_in_order())
print("Movies sorted by average rating (descending):", movie_ratings.get_movies_in_reverse_order())

print()
# Filter movies with specific rating
print("Movies with rating 4:", movie_ratings.get_movies_with_rating(4))

print()
# Query total watch time for time periods from hour 0 to 10
total_watch_time, content_times = user1.seg_tree.time_query(user1.seg_tree.root, 0, 10)
print(f"Total Watch Time for user1 from hour 0 to 10: {total_watch_time} minutes")
print("User1 movie Watch Times:", content_times)

print()
# Get trending content based on a watch time threshold
threshold = 60
trending_content = user1.seg_tree.get_trending_content(user1.seg_tree.root, threshold)
print(f"Trending Content for user1(Threshold {threshold} minutes): {trending_content}")

print()
#get popular content
top_n=2
popular = SegmentTree.popular_content(users, top_n)
print("The popular contents and their views are",popular)