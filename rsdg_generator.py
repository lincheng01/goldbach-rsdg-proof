"""
RSD格生成与验证脚本
递归自相似对偶格（Recursive Self-similar Dual Grid）
作者：元淬认知生态
"""

import math
from typing import List, Tuple, Set

class RSDGrid:
    """递归自相似对偶格"""
    def __init__(self, depth: int):
        self.depth = depth
        self.points = []
        self._generate(level=0, origin=0+0j, scale=1.0)
    
    def _generate(self, level: int, origin: complex, scale: float):
        if level > self.depth:
            return
        point_a = origin + scale
        point_b = origin + scale * 1j
        self.points.extend([point_a, point_b])
        self._generate(level+1, point_a, scale * 2)
        self._generate(level+1, point_b, scale * 2)
    
    def get_points(self):
        return self.points

def project_to_integer(point: complex) -> int:
    return int(abs(point))

def extract_prime_set(projections: Set[int]) -> Set[int]:
    sorted_proj = sorted(projections)
    primes = set()
    for i, val in enumerate(sorted_proj):
        if val < 2:
            continue
        divisible = False
        for smaller in sorted_proj[:i]:
            if smaller >= 2 and val % smaller == 0:
                divisible = True
                break
        if not divisible:
            primes.add(val)
    return primes

def verify_goldbach(primes: Set[int], max_even: int) -> List[Tuple[int, int, int]]:
    prime_list = sorted(primes)
    results = []
    for even in range(4, max_even+1, 2):
        found = False
        for p in prime_list:
            if p > even // 2:
                break
            q = even - p
            if q in primes:
                results.append((even, p, q))
                found = True
                break
        if not found:
            results.append((even, 0, 0))
    return results

def main():
    print("=== RSD格生成与验证 ===")
    depth = 5
    grid = RSDGrid(depth)
    print(f"递归深度：{depth}")
    print(f"总格点数：{len(grid.points)}")
    
    projections = set()
    for pt in grid.points:
        proj = project_to_integer(pt)
        if proj > 0:
            projections.add(proj)
    print(f"投影集合大小：{len(projections)}")
    
    primes = extract_prime_set(projections)
    print(f"素数集合大小：{len(primes)}")
    print(f"素数列表：{sorted(primes)}")
    
    max_even = 1000
    results = verify_goldbach(primes, max_even)
    successes = [r for r in results if r[1] != 0]
    failures = [r for r in results if r[1] == 0]
    print(f"\n偶数验证（4~{max_even}）：")
    print(f"成功：{len(successes)}，失败：{len(failures)}")
    if failures:
        print(f"失败偶数：{[r[0] for r in failures]}")
    else:
        print("全部成功！")
    print("=== 验证完成 ===")

if __name__ == "__main__":
    main()