#include "common.h"
#include <stdint.h>

/* a growing text */
typedef struct { char *at; size_t length, room; } text;

static void put(text *t, const char *s, size_t n) {
    if (t->length + n > t->room) t->at = realloc(t->at, t->room = (t->length + n) * 2);
    memcpy(t->at + t->length, s, n), t->length += n;
}

/* a text as JSON writes it, in quotes: letters outside ASCII as \uXXXX */
static void json_text(text *out, const char *s, size_t length) {
    const unsigned char *at = (const unsigned char *)s, *end = at + length;
    char number[16];
    put(out, "\"", 1);
    while (at < end) {
        static const char named[] = "\"\\\n\r\t\b\f", as[] = "\"\\nrtbf"; /* a newline is written \\n, ... */
        const char *one = *at ? strchr(named, *at) : NULL;
        if (one) { char two[2] = {'\\', as[one - named]}; put(out, two, 2), at++; continue; }
        if (*at >= 32 && *at < 127) { put(out, (const char *)at++, 1); continue; }
        unsigned c = *at++;
        int more = c < 0x80 ? 0 : c >= 0xF0 ? 3 : c >= 0xE0 ? 2 : 1;
        long code = more ? c & (0x3F >> more) : c;
        for (; more && at < end; more--) code = code << 6 | (*at++ & 63);
        if (code >= 0x10000) {
            code -= 0x10000;
            put(out, number, (size_t)snprintf(number, sizeof number, "\\u%04x\\u%04x", (unsigned)(0xD800 + (code >> 10)), (unsigned)(0xDC00 + (code & 1023))));
        } else put(out, number, (size_t)snprintf(number, sizeof number, "\\u%04x", (unsigned)code));
    }
    put(out, "\"", 1);
}

typedef struct { const char *name; piece value; } row; /* a table of one word */

int main(void) {
    size_t length, count;
    char *data = read_line(&length);
    piece *found = words_of(data, length, &count);
    row *rows = malloc((count ? count : 1) * sizeof *rows);
    for (size_t i = 0; i < count; i++) rows[i] = (row){"word", found[i]};
    text out = {0};
    put(&out, "[", 1);
    for (size_t i = 0; i < count; i++) {
        if (i) put(&out, ", ", 2);
        put(&out, "{", 1);
        json_text(&out, rows[i].name, strlen(rows[i].name));
        put(&out, ": ", 2);
        json_text(&out, rows[i].value.at, rows[i].value.length);
        put(&out, "}", 1);
    }
    put(&out, "]", 1);
    printf("%zu\n", letters(out.at, out.length));
    out.length = 0;
    json_text(&out, data, length);
    printf("%zu\n", letters(out.at, out.length));
    free(out.at), free(rows), free(found), free(data);
    return 0;
}
