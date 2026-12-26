// 169. Majority Element

// Given an array nums of size n, return the majority element.

// The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

// Example 1:

// Input: nums = [3,2,3]
// Output: 3

// Example 2:

// Input: nums = [2,2,1,1,1,2,2]
// Output: 2

package main

import "fmt"

func majorityElement(nums []int) int {
	count := make(map[int]int)
	for _, v := range nums {
		if quantidade, ok := count[v]; ok {
			count[v] = quantidade + 1
		} else {
			count[v] = 1
		}
	}

	max_val, idx := 0, 0
	for i, valor := range count {
		if valor > max_val {
			max_val = valor
			idx = i
		}
	}
	return idx
}

func main() {
	fmt.Println(majorityElement([]int{3, 2, 3}))
	fmt.Println(majorityElement([]int{2, 2, 1, 1, 1, 2, 2}))
}
