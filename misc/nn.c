#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef struct Tensor
{
    size_t ndim;
    size_t *dims;
    float *data;
} Tensor;

Tensor *tensor_empty(size_t ndim)
{
    Tensor *x = malloc(sizeof(Tensor));
    x->ndim = 2;
    

    return x;
}

int main()
{
    Tensor *x = malloc(sizeof(Tensor));
    x->ndim = 2;
    x->dims = malloc(sizeof(size_t) * x->ndim);
    x->dims[0] = 2;
    x->dims[1] = 2;

    printf("%ld\n", x->ndim);
    printf("Hello, World!\n");
    return 0;
}