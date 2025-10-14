package main

import (
	"fmt"
	"time"
)

func printNumbers(start, end int) {
	for i := start; i <= end; i++ {
		fmt.Println(i)
		time.Sleep(100 * time.Millisecond) // Adding a small delay to see the concurrent execution
	}
}

func main() {
	// Start a goroutine to print numbers 1 to 10
	go printNumbers(1, 10)

	// Wait a bit to allow the goroutine to finish printing
	time.Sleep(2 * time.Second)
}