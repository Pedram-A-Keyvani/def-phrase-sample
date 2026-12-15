#define _GNU_SOURCE
#include "common.h"
#include "replace.h"

int main(void) {
    size_t length, n;
    char *data = read_line(&length);
    char *swapped = replaced(data, length, ",", "; ", &n);
    printf("%zu\n", letters(swapped, n));
    free(swapped), free(data);
    return 0;
}
