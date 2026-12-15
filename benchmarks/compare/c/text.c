#define _GNU_SOURCE
#include "common.h"
#include "replace.h"

/* the parts of TEXT between each SEPARATOR, without the spaces around them */
static piece *split(const char *text, size_t length, const char *by, size_t *count) {
    size_t b = strlen(by), room = 16;
    piece *parts = malloc(room * sizeof *parts);
    *count = 0;
    for (size_t from = 0;;) {
        const char *next = memmem(text + from, length - from, by, b);
        size_t to = next ? (size_t)(next - text) : length, start = from;
        while (start < to && isspace((unsigned char)text[start])) start++;
        while (to > start && isspace((unsigned char)text[to - 1])) to--;
        if (*count == room) parts = realloc(parts, (room *= 2) * sizeof *parts);
        parts[(*count)++] = (piece){text + start, to - start};
        if (!next) break;
        from = (size_t)(next - text) + b;
    }
    return parts;
}

int main(void) {
    size_t length, count, n;
    char *data = read_line(&length);
    piece *parts = split(data, length, ",", &count);
    char *swapped = replaced(data, length, ",", "; ", &n);
    printf("%zu\n%zu\n", count, letters(swapped, n));
    free(swapped), free(parts), free(data);
    return 0;
}
