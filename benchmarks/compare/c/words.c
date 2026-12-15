#include "common.h"

int main(void) {
    size_t length, count;
    char *data = read_line(&length);
    piece *found = words_of(data, length, &count);
    size_t total = 0;
    for (size_t i = 0; i < count; i++) total += letters(found[i].at, found[i].length);
    printf("%zu\n%zu\n", count, total);
    free(found), free(data);
    return 0;
}
