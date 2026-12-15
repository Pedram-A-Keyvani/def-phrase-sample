/* What the text benchmarks share: reading the line, and the words and letters of a text. */
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { const char *at; size_t length; } piece;

/* the line given, without its newline */
static inline char *read_line(size_t *length) {
    char *line = NULL;
    size_t room = 0;
    ssize_t n = getline(&line, &room, stdin);
    if (n < 0) n = 0;
    if (n && line[n - 1] == '\n') line[--n] = 0;
    *length = (size_t)n;
    return line;
}

/* the words of a text, split at spaces */
static inline piece *words_of(const char *text, size_t length, size_t *count) {
    piece *words = NULL;
    size_t room = 0;
    *count = 0;
    for (size_t at = 0; at < length;) {
        while (at < length && isspace((unsigned char)text[at])) at++;
        size_t from = at;
        while (at < length && !isspace((unsigned char)text[at])) at++;
        if (at == from) break;
        if (*count == room) words = realloc(words, (room = room ? room * 2 : 16) * sizeof *words);
        words[(*count)++] = (piece){text + from, at - from};
    }
    return words;
}

/* how many letters (UTF-8 characters) a text has */
static inline size_t letters(const char *text, size_t length) {
    size_t n = 0;
    for (size_t i = 0; i < length; i++) n += ((unsigned char)text[i] & 0xC0) != 0x80;
    return n;
}
