package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
	"unicode/utf8"
)

func main() {
	data, _ := bufio.NewReaderSize(os.Stdin, 1<<20).ReadString('\n')
	found := strings.Fields(data)
	letters := 0
	for _, word := range found {
		letters += utf8.RuneCountInString(word)
	}
	fmt.Println(len(found))
	fmt.Println(letters)
}
