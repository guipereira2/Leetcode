// 139. Word Break

// Given a string s and a dictionary of strings wordDict, return true if s can be segmented into a space-separated sequence of one or more dictionary words.

// Note that the same word in the dictionary may be reused multiple times in the segmentation.

// Example 1:

// Input: s = "leetcode", wordDict = ["leet","code"]
// Output: true
// Explanation: Return true because "leetcode" can be segmented as "leet code".

// Example 2:

// Input: s = "applepenapple", wordDict = ["apple","pen"]
// Output: true
// Explanation: Return true because "applepenapple" can be segmented as "apple pen apple".
// Note that you are allowed to reuse a dictionary word.

// Example 3:

// Input: s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]
// Output: false

package main

import (
	"fmt"
	"slices"
	"strings"
)

func wordBreak(s string, wordDict []string) bool {
	cache := map[string]bool{}
	var search func(string) bool
	search = func(resto string) bool {

		if len(resto) == 0 {
			return true
		} else if val, ok := cache[resto]; val == false && ok == true {
			return false
		}

		possible := ""

		for _, v := range resto {
			possible += string(v)
			if slices.Contains(wordDict, possible) {
				resto := strings.TrimPrefix(resto, possible)

				if search(resto) {
					return true
				} else {
					cache[resto] = false
				}
			}
		}

		return false
	}

	return search(s)
}

func main() {
	fmt.Println(wordBreak("leetcode", []string{"leet", "code"}))
	fmt.Println(wordBreak("applepenapple", []string{"apple", "pen"}))
	fmt.Println(wordBreak("catsandog", []string{"cats", "dog", "sand", "and", "cat"}))
	fmt.Println(wordBreak("aaaaaaa", []string{"aaaa", "aaa"}))
	fmt.Println(wordBreak("goalspecial", []string{"go", "goal", "goals", "special"}))
}
