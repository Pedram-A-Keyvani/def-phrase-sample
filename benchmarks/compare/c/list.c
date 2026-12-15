#include <stdio.h>
#include <stdlib.h>

int main(void) {
    long size;
    if (scanf("%ld", &size) != 1) return 1;
    long *items = NULL;
    size_t count = 0, room = 0;
    for (long n = 1; n <= size; n++) {
        if (count == room) items = realloc(items, (room = room ? room * 2 : 16) * sizeof *items);
        items[count++] = n;
    }
    long sum = 0, largest = items[0];
    for (size_t i = 0; i < count; i++) {
        sum += items[i];
        if (items[i] > largest) largest = items[i];
    }
    printf("%zu\n%ld\n%ld\n", count, sum, largest);
    free(items);
    return 0;
}
