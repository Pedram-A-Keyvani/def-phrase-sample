#include <stdio.h>
#include <stdlib.h>

static long fibonacci(long n) {
    return n < 2 ? n : fibonacci(n - 1) + fibonacci(n - 2);
}

int main(void) {
    long size;
    if (scanf("%ld", &size) != 1) return 1;
    printf("%ld\n", fibonacci(size));
    return 0;
}
