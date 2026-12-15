package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
	"unicode/utf16"
	"unicode/utf8"
)

// jsonText writes a text as JSON writes it, in quotes: letters outside ASCII as \uXXXX.
func jsonText(out *strings.Builder, text string) {
	out.WriteByte('"')
	for _, c := range text {
		switch {
		case c == '"':
			out.WriteString(`\"`)
		case c == '\\':
			out.WriteString(`\\`)
		case c == '\n':
			out.WriteString(`\n`)
		case c == '\r':
			out.WriteString(`\r`)
		case c == '\t':
			out.WriteString(`\t`)
		case c == '\b':
			out.WriteString(`\b`)
		case c == '\f':
			out.WriteString(`\f`)
		case c >= ' ' && c <= '~':
			out.WriteRune(c)
		case c >= 0x10000:
			high, low := utf16.EncodeRune(c)
			fmt.Fprintf(out, `\u%04x\u%04x`, high, low)
		default:
			fmt.Fprintf(out, `\u%04x`, c)
		}
	}
	out.WriteByte('"')
}

func main() {
	data, _ := bufio.NewReaderSize(os.Stdin, 1<<20).ReadString('\n')
	data = strings.TrimSuffix(data, "\n")
	var rows []map[string]string
	for _, word := range strings.Fields(data) {
		rows = append(rows, map[string]string{"word": word})
	}
	var out strings.Builder
	out.WriteByte('[')
	for i, row := range rows {
		if i > 0 {
			out.WriteString(", ")
		}
		out.WriteByte('{')
		j := 0
		for name, value := range row {
			if j > 0 {
				out.WriteString(", ")
			}
			jsonText(&out, name)
			out.WriteString(": ")
			jsonText(&out, value)
			j++
		}
		out.WriteByte('}')
	}
	out.WriteByte(']')
	fmt.Println(utf8.RuneCountInString(out.String()))
	var whole strings.Builder
	jsonText(&whole, data)
	fmt.Println(utf8.RuneCountInString(whole.String()))
}
