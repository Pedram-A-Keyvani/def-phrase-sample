#include "common.h"
#include <stdint.h>

/* the code of the letter that starts at s */
static long code_at(const unsigned char *s) {
    if (s[0] < 0x80) return s[0];
    int more = s[0] >= 0xF0 ? 3 : s[0] >= 0xE0 ? 2 : 1;
    long code = s[0] & (0x3F >> more);
    for (int i = 1; i <= more; i++) code = code << 6 | (s[i] & 63);
    return code;
}

int main(void) {
    size_t length, count;
    char *data = read_line(&length);
    piece *found = words_of(data, length, &count);
    long total = 0;
    for (size_t i = 0; i < count; i++) {
        piece w = found[i];
        size_t second = 1;
        while (second < w.length && ((unsigned char)w.at[second] & 0xC0) == 0x80) second++;
        total += code_at((const unsigned char *)w.at + second);
        size_t from = 0, to = w.length;
        while (from < to && isspace((unsigned char)w.at[from])) from++;
        while (to > from && isspace((unsigned char)w.at[to - 1])) to--;
        total += (long)letters(w.at + from, to - from);
    }
    printf("%ld\n", total);
    free(found), free(data);
    return 0;
}
