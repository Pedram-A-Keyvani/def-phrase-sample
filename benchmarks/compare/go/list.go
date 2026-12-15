package main

import "fmt"

func main() {
	var size int64
	fmt.Scan(&size)
	var items []int64
	for n := int64(1); n <= size; n++ {
		items = append(items, n)
	}
	sum, largest := int64(0), items[0]
	for _, item := range items {
		sum += item
		if item > largest {
			largest = item
		}
	}
	fmt.Println(len(items))
	fmt.Println(sum)
	fmt.Println(largest)
}
