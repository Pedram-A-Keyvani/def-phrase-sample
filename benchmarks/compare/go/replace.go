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
	data = strings.TrimSuffix(data, "\n")
	swapped := strings.ReplaceAll(data, ",", "; ")
	fmt.Println(utf8.RuneCountInString(swapped))
}
