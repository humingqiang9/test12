package main

import (
	"fmt"
	"sync"
)

func printNums(wg *sync.WaitGroup, start, end int) {
	for i := start; i <= end; i++ {
		wg.Add(1)
		go func(num int) {
			defer wg.Done()
			fmt.Println(num)
		}(i)
	}
}

func main() {
	var wg sync.WaitGroup
	printNums(&wg, 1, 10)
	wg.Wait()
}