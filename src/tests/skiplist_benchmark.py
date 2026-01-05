import time
import random
from typing import List, Dict
from skiplists import SkipList


class SkipListBenchmark:
    """Class để benchmark performance của SkipList operations"""
    
    def __init__(self):
        self.results = {}
    
    def test_operations(self, n: int, data_list: List[int]) -> Dict[str, float]:
        """
        Test và đo thời gian thực hiện các operations của SkipList
        
        Args:
            n: Số lượng phần tử
            data_list: List dữ liệu random với size n
            
        Returns:
            Dictionary chứa thời gian thực hiện của mỗi operation (seconds)
        """
        results = {
            'n': n,
            'insert_time': 0.0,
            'search_time': 0.0,
            'delete_time': 0.0,
            'total_time': 0.0
        }
        
        # Test INSERT
        sl = SkipList()
        start_time = time.perf_counter()
        for value in data_list:
            sl.insert(value)
        insert_time = time.perf_counter() - start_time
        results['insert_time'] = insert_time
        
        # Test SEARCH
        num_search = n // 2 
        existing_keys = random.sample(data_list, int(num_search * 0.8))
        non_existing_keys = [random.randint(max(data_list) + 1, max(data_list) + n) 
                            for _ in range(int(num_search * 0.2))]
        search_keys = existing_keys + non_existing_keys
        random.shuffle(search_keys)
        
        start_time = time.perf_counter()
        for key in search_keys:
            sl.search(key)
        search_time = time.perf_counter() - start_time
        results['search_time'] = search_time
        
        # Test DELETE
        delete_keys = random.sample(data_list, n // 2)
        
        start_time = time.perf_counter()
        for key in delete_keys:
            sl.delete(key)
        delete_time = time.perf_counter() - start_time
        results['delete_time'] = delete_time
        
        results['total_time'] = insert_time + search_time + delete_time
        
        return results
    
    def run_multiple_tests(self, sizes: List[int], num_trials: int = 5) -> Dict:
        """
        Chạy nhiều tests với các kích thước khác nhau
        
        Args:
            sizes: List các kích thước n để test
            num_trials: Số lần chạy mỗi test để lấy trung bình
            
        Returns:
            Dictionary chứa kết quả của tất cả tests
        """
        all_results = []
        
        for n in sizes:
            print(f"Testing with n={n}...")
            trial_results = []
            
            for trial in range(num_trials):
                # Generate random data
                data_list = random.sample(range(n * 10), n)
                
                # Run test
                result = self.test_operations(n, data_list)
                trial_results.append(result)
            
            # Tính trung bình
            avg_result = {
                'n': n,
                'insert_time': sum(r['insert_time'] for r in trial_results) / num_trials,
                'search_time': sum(r['search_time'] for r in trial_results) / num_trials,
                'delete_time': sum(r['delete_time'] for r in trial_results) / num_trials,
                'total_time': sum(r['total_time'] for r in trial_results) / num_trials,
            }
            
            all_results.append(avg_result)
            print(f"  Insert: {avg_result['insert_time']:.6f}s")
            print(f"  Search: {avg_result['search_time']:.6f}s")
            print(f"  Delete: {avg_result['delete_time']:.6f}s")
            print(f"  Total:  {avg_result['total_time']:.6f}s\n")
        
        return {
            'results': all_results,
            'sizes': sizes,
            'num_trials': num_trials
        }


def generate_random_data(n: int) -> List[int]:
    """
    Generate random data list
    
    Args:
        n: Số lượng phần tử
        
    Returns:
        List các số nguyên random không trùng lặp
    """
    return random.sample(range(n * 10), n)


# Example usage
if __name__ == "__main__":
    benchmark = SkipListBenchmark()
    
    # Test với một kích thước cụ thể
    print("=" * 60)
    print("Single Test Example")
    print("=" * 60)
    n = 1000
    data = generate_random_data(n)
    result = benchmark.test_operations(n, data)
    print(f"Results for n={n}:")
    print(f"  Insert time: {result['insert_time']:.6f} seconds")
    print(f"  Search time: {result['search_time']:.6f} seconds")
    print(f"  Delete time: {result['delete_time']:.6f} seconds")
    print(f"  Total time:  {result['total_time']:.6f} seconds")
    
    print("\n" + "=" * 60)
    print("Multiple Tests with Different Sizes")
    print("=" * 60)
    # Test với nhiều kích thước khác nhau
    sizes = [100, 500, 1000, 5000, 10000]
    results = benchmark.run_multiple_tests(sizes, num_trials=3)
