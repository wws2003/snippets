from typing import List
from collections import OrderedDict
import heapq
from queue import PriorityQueue
from sortedcontainers import SortedList

class ProjectNode:
    def __init__(self, project_id: int, capital: int, profit: int):
        self.project_id = project_id
        self.capital = capital
        self.profit = profit
        self.next = None

class ProjectLinkedList:
    def __init__(self):
        self.root = ProjectNode(-1, -1, -1)  # Dummy root
        self.tail = self.root
        self.size = 0
    
    def append(self, project_id: int, capital: int, profit: int):
        new_node = ProjectNode(project_id, capital, profit)
        self.tail.next = new_node
        self.tail = new_node
        self.size += 1

    is_empty = lambda self: self.root.next is None

    largetst_capital = lambda self: self.tail.capital
    
    smallest_capital = lambda self: self.root.next.capital

    def traverse_pop_and_push_back(self, capital_limit: int):
        current = self.root.next
        prev = self.root

        # Try a trick to go strait to the most profitable project
        start_pointer = current
        max_profit = -1
        while current and current.capital <= capital_limit:
            if current.profit > max_profit:
                max_profit = current.profit
                start_pointer = current
            current = current.next

        current = start_pointer
        while current:
            # Remove current node
            prev.next = current.next
            self.size -= 1
            # Yield current node for processing if possible
            if current.capital <= capital_limit:
                yield current.project_id, current.profit
                # Push back to the previous location
                prev.next = current
                self.size += 1
                # Update cursors
                prev = current
                current = current.next
            else:
                # Push back to the previous location
                prev.next = current
                self.size += 1
                break


class KeyedPriorityQueue:
    def __init__(self):
        self.sorted_list = SortedList()
        self.key_map = {}
        # self.removed_keyset = set()

    def add(self, key, profit):
        item = (profit, key)
        self.sorted_list.add(item)
        self.key_map[key] = item

    def remove(self, key):
        # if key not in self.key_map:
        #     return
        self.sorted_list.remove(self.key_map[key])
        # del self.key_map[key]
        # # Dont touch the sorted_list, lazy removal
        # self.removed_keyset.add(key)

    def restore(self, key):
        # if key not in self.removed_keyset:
        #     return
        # # Just restore in key_map
        # self.removed_keyset.remove(key)
        # if key not in self.key_map:
        #     return
        # item = (self.key_map[key][0], key)
        self.sorted_list.add(self.key_map[key])

    def sum_n_largest_profits(self, k):
        # sum = 0
        # count = 0
        # for profit, _ in self.sorted_list[-k:]:
        #     sum += profit
        #     count += 1
        total = 0
        count = 0
        for profit, _ in reversed(self.sorted_list):
            if count >= k:
              return total
            total += profit
            count += 1
        return total

class Solution:
    def __init__(self):
        self.maximized_capital = 0

    def findMaximizedCapital2(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        selected_projects_count = 0
        k = min(k, len(profits))

        sorted_projects_by_profit = SortedList()
        for i, p in enumerate(profits):
            sorted_projects_by_profit.add((p, i))

        while selected_projects_count < k:
            # Find affordable project with the largest profit (if there are multiple, pick the one with the smallest capital requirement)
            # Update the capital adding the profit of the selected project
            # If there is no affordable project, just return the current capital
            # Continue until k projects are selected or there is no affordable project
            
            best_project_profit = None
            for project_profit in reversed(sorted_projects_by_profit):
                if capital[project_profit[1]] <= w:
                    best_project_profit = project_profit
                    break
            
            if best_project_profit is None:
                return w
            w += best_project_profit[0]
            # Mark project as taken
            sorted_projects_by_profit.remove(best_project_profit)
            selected_projects_count += 1

        return w

    def findMaximizedCapital2(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        # Sort projects by ascending capital requirement
        sorted_projects_by_capital = sorted(enumerate(capital), key=lambda x: (x[1], -profits[x[0]]))
        
        projects = ProjectLinkedList()
        profits_queue = KeyedPriorityQueue()
        for project_id, cap in sorted_projects_by_capital:
            projects.append(project_id, cap, profits[project_id])
            profits_queue.add(project_id, profits[project_id])

        return w + self._largest_profit_in_remaining_projects(k, w, projects, profits_queue)
    
    def _largest_profit_in_remaining_projects(self, k, w, 
                  projects: ProjectLinkedList, 
                  profits_queue: KeyedPriorityQueue):
        
        if k == 0 or projects.is_empty():
            # Update maximized capital
            if w > self.maximized_capital:
                self.maximized_capital = w
            return 0
        
        # Find all affordable projects
        if projects.smallest_capital() > w:
            # Update maximized capital
            if w > self.maximized_capital:
                self.maximized_capital = w
            return 0
    
        # If we can afford all remaining projects, just take k-most profitable of them all
        if projects.largetst_capital() <= w:
            number_of_projects_to_take = min(k, projects.size)
            # Get the k-most profitable projects            
            sum_top_profits = profits_queue.sum_n_largest_profits(number_of_projects_to_take)
            # Update maximized capital
            total_capital = w + sum_top_profits

            if total_capital > self.maximized_capital:
                self.maximized_capital = total_capital
            return sum_top_profits
        
        # Just try all affordable projects and pick the best path
        max_profit_from_remaining_projects = 0

        max_profit_to_start = 0
        for project_id, project_profit in projects.traverse_pop_and_push_back(w):
            if project_profit <= max_profit_to_start:
                continue
            max_profit_to_start = project_profit

            next_k = k - 1
            new_capital = w + project_profit
            
            # Recurse with one less project to select
            profits_queue.remove(project_id)  # Mark this project as taken
            
            # Prune paths that cannot improve the maximized capital
            potential_remaining_profit = profits_queue.sum_n_largest_profits(next_k)

            if project_profit + potential_remaining_profit <= max_profit_from_remaining_projects:
                profits_queue.restore(project_id)  # Mark this project as not taken
                continue  # Prune this path

            if new_capital + potential_remaining_profit <= self.maximized_capital:
                profits_queue.restore(project_id)  # Mark this project as not taken
                continue  # Prune this path

            new_profit = project_profit + self._largest_profit_in_remaining_projects(next_k, new_capital, projects, profits_queue)
            if new_profit > max_profit_from_remaining_projects:
                max_profit_from_remaining_projects = new_profit
            
            profits_queue.restore(project_id)  # Mark this project as not taken

        return max_profit_from_remaining_projects