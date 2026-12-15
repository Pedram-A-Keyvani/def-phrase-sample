#include <stdio.h>

int main(void) {
    long size, total = 0;
    if (scanf("%ld", &size) != 1) return 1;
    for (long n = 1; n <= size; n++)
        total = total > n ? total - n : total + n + 7;
    printf("%ld\n", total);
    return 0;
}
