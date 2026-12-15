/* TEXT with OLD replaced by NEW, in a new text */
static char *replaced(const char *text, size_t length, const char *old, const char *by, size_t *out) {
    size_t o = strlen(old), b = strlen(by), room = length + 1, n = 0;
    char *done = malloc(room);
    for (size_t at = 0; at < length;) {
        const char *found = memmem(text + at, length - at, old, o);
        size_t to = found ? (size_t)(found - text) : length;
        if (n + (to - at) + b + 1 > room) done = realloc(done, room = (n + (to - at) + b + 1) * 2);
        memcpy(done + n, text + at, to - at), n += to - at;
        if (!found) break;
        memcpy(done + n, by, b), n += b;
        at = to + o;
    }
    done[n] = 0;
    *out = n;
    return done;
}
