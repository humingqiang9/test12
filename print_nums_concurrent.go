package main

import (
	"fmt"
)

func printNum(num int, done chan bool) {
	fmt.Println(num)
	done <- true
}

func main() {
	done := make(chan bool)

	for i := 1; i <= 10; i++ {
		go printNum(i, done)
	}

	// Wait for all goroutines to finish
	for i := 1; i <= 10; i++ {
		<-done
	}
}