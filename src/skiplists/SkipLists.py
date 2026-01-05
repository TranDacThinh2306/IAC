import random
import matplotlib.pyplot as plt

MAX_LEVEL = 6
P = 0.5

class SkipListNode:
    def __init__(self, key, level):
        self.key = key
        self.forward = [None] * (level + 1)

class SkipList:
    def __init__(self):
        self.level = 0
        self.head = SkipListNode(-float("inf"), MAX_LEVEL)

    def random_level(self):
        lvl = 0
        while random.random() < P and lvl < MAX_LEVEL:
            lvl += 1
        return lvl
    
    def search(self, key):
        cur = self.head
        for i in range(self.level, -1, -1):
            while cur.forward[i] and cur.forward[i].key < key:
                cur = cur.forward[i]
        cur = cur.forward[0]
        return cur is not None and cur.key == key
    
    def insert(self, key):
        update = [None] * (MAX_LEVEL + 1)
        cur = self.head
        path = []

        for i in range(self.level, -1, -1):
            if cur.key != -float("inf"):
                path.append((cur.key, i))
            
            while cur.forward[i] and cur.forward[i].key < key:
                cur = cur.forward[i]
                if cur.key != -float("inf"):
                    path.append((cur.key, i))
            update[i] = cur

        cur = cur.forward[0]

        if cur and cur.key == key:
            return False, []

        new_level = self.random_level()

        if new_level > self.level:
            for i in range(self.level + 1, new_level + 1):
                update[i] = self.head
            self.level = new_level

        new_node = SkipListNode(key, new_level)

        for i in range(new_level + 1):
            new_node.forward[i] = update[i].forward[i]
            update[i].forward[i] = new_node
        
        return True, path

    def delete(self, key):
        update = [None] * (MAX_LEVEL + 1)
        cur = self.head
        path = [] 

        for i in range(self.level, -1, -1):
            if cur.key != -float("inf"):
                path.append((cur.key, i))
            
            while cur.forward[i] and cur.forward[i].key < key:
                cur = cur.forward[i]
                if cur.key != -float("inf"):
                    path.append((cur.key, i))
            update[i] = cur

        cur = cur.forward[0]

        if cur and cur.key == key:
            for i in range(self.level + 1):
                if update[i].forward[i] != cur:
                    continue
                update[i].forward[i] = cur.forward[i]

            while self.level > 0 and self.head.forward[self.level] is None:
                self.level -= 1
            
            return True, path
        
        return False, []
    
    def range_query(self, start_key, end_key):
        """Tìm tất cả các node có key trong khoảng [start_key, end_key]"""
        result = []
        path = []
        
        cur = self.head
        for i in range(self.level, -1, -1):
            if cur.key != -float("inf"):
                path.append((cur.key, i))
            
            while cur.forward[i] and cur.forward[i].key < start_key:
                cur = cur.forward[i]
                if cur.key != -float("inf"):
                    path.append((cur.key, i))
    
        cur = cur.forward[0]
        
        while cur and cur.key <= end_key:
            result.append(cur.key)
            path.append((cur.key, 0))
            cur = cur.forward[0]
    
        return result, path
                
    def visualize(self):
        _, ax = plt.subplots(figsize=(10, 4))

        node_positions = {}
        x = 0

        cur = self.head.forward[0]
        while cur:
            node_positions[cur.key] = x
            x += 1
            cur = cur.forward[0]

        for lvl in range(self.level + 1):
            cur = self.head.forward[lvl]
            y = lvl
            while cur:
                ax.scatter(node_positions[cur.key], y, s=100)
                ax.text(node_positions[cur.key], y + 0.1, str(cur.key),
                        ha='center', fontsize=9)
                cur = cur.forward[lvl]

        ax.set_yticks(range(self.level + 1))
        ax.set_yticklabels([f"Level {i}" for i in range(self.level + 1)])
        ax.set_xlabel("Node order")
        ax.set_title("Skip List Visualization")
        ax.grid(True)

        plt.show()
