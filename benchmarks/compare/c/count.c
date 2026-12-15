#include "common.h"
#include <stdint.h>

/* a table of words and how often each was seen: open addressing, grown at half full */
typedef struct { piece word; long seen; } entry;
typedef struct { entry *at; size_t room, used; } table;

static uint64_t hash(piece w) {
    uint64_t h = 1469598103934665603u;
    for (size_t i = 0; i < w.length; i++) h = (h ^ (unsigned char)w.at[i]) * 1099511628211u;
    return h;
}

static entry *slot(table *t, piece w) {
    for (size_t i = hash(w) & (t->room - 1);; i = (i + 1) & (t->room - 1)) {
        entry *e = &t->at[i];
        if (!e->word.at || (e->word.length == w.length && !memcmp(e->word.at, w.at, w.length))) return e;
    }
}

static void seen(table *t, piece w) {
    if (t->used * 2 >= t->room) {
        table bigger = {calloc(t->room * 2, sizeof(entry)), t->room * 2, 0};
        for (size_t i = 0; i < t->room; i++)
            if (t->at[i].word.at) *slot(&bigger, t->at[i].word) = t->at[i], bigger.used++;
        free(t->at);
        *t = bigger;
    }
    entry *e = slot(t, w);
    if (!e->word.at) e->word = w, t->used++;
    e->seen++;
}

static long at(table *t, const char *word) {
    entry *e = slot(t, (piece){word, strlen(word)});
    return e->word.at ? e->seen : 0;
}

int main(void) {
    size_t length, count;
    char *data = read_line(&length);
    piece *found = words_of(data, length, &count);
    table counts = {calloc(16, sizeof(entry)), 16, 0};
    for (size_t i = 0; i < count; i++) seen(&counts, found[i]);
    printf("%zu\n%ld\n%ld\n", counts.used, at(&counts, "w7"), at(&counts, "w500"));
    free(counts.at), free(found), free(data);
    return 0;
}
