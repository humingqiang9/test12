package main

import (
	"fmt"
)

func printNumbers(ch chan int, start, end int) {
	for i := start; i <= end; i++ {
		ch <- i // Send number to channel
	}
	close(ch) // Close channel when done
}

func main() {
	ch := make(chan int)

	// Start the goroutine
	go printNumbers(ch, 1, 10)

	// Receive and print numbers from the channel
	for num := range ch {
		fmt.Println(num)
	}
}