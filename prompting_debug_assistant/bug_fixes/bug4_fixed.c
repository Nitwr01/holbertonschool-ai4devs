#include <stdio.h>
#include <string.h>

/* Copy src into dst in reverse order. dst must hold strlen(src) + 1 bytes. */
void reverse_copy(char *dst, const char *src)
{
    size_t len = strlen(src);
    size_t i;

    for (i = 0; i < len; i++)
        dst[i] = src[len - 1 - i];
    dst[len] = '\0';
}

int main(void)
{
    char out[32];

    reverse_copy(out, "Holberton");
    printf("[%s]\n", out);
    return (0);
}
