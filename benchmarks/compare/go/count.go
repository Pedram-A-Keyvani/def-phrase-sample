package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func main() {
	data, _ := bufio.NewReaderSize(os.Stdin, 1<<20).ReadString('\n')
	counts := map[string]int{}
	for _, word := range strings.Fields(data) {
		counts[word]++
	}
	fmt.Println(len(counts))
	fmt.Println(counts["w7"])
	fmt.Println(counts["w500"])
}
