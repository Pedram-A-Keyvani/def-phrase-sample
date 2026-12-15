package main

import "fmt"

func fibonacci(n int64) int64 {
	if n < 2 {
		return n
	}
	return fibonacci(n-1) + fibonacci(n-2)
}

func main() {
	var size int64
	fmt.Scan(&size)
	fmt.Println(fibonacci(size))
}
