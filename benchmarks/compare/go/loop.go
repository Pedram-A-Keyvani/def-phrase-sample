package main

import "fmt"

func main() {
	var size, total int64
	fmt.Scan(&size)
	for n := int64(1); n <= size; n++ {
		if total > n {
			total -= n
		} else {
			total += n + 7
		}
	}
	fmt.Println(total)
}
