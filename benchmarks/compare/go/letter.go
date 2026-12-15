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
	found := 0
	for _, word := range strings.Fields(data) {
		_, first := utf8.DecodeRuneInString(word)
		second, _ := utf8.DecodeRuneInString(word[first:])
		found += int(second)
		found += utf8.RuneCountInString(strings.TrimSpace(word))
	}
	fmt.Println(found)
}
