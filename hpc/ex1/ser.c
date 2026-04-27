#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main() {
    int m, n, p, i, j, k;
    FILE *fp = fopen("input.txt", "r");
    if (!fp) { perror("File opening failed"); return 1; }

    fscanf(fp, "%d %d %d", &m, &n, &p);

    int *a = malloc(m * n * sizeof(int));
    int *b = malloc(n * p * sizeof(int));
    int *res = malloc(m * p * sizeof(int));

    for(i=0; i<m*n; i++) fscanf(fp, "%d", &a[i]);
    for(i=0; i<n*p; i++) fscanf(fp, "%d", &b[i]);
    fclose(fp);

    struct timespec t1, t2;
    clock_gettime(CLOCK_MONOTONIC, &t1);

    for(i=0; i<m; i++) {
        for(j=0; j<p; j++) {
            res[i*p+j] = 0;
            for(k=0; k<n; k++) {
                res[i*p+j] += a[i*n+k] * b[k*p+j];
            }
        }
    }

    clock_gettime(CLOCK_MONOTONIC, &t2);
    double t_ser = (t2.tv_sec - t1.tv_sec) + (t2.tv_nsec - t1.tv_nsec) / 1e9;

    printf("Serial Execution Time: %lf seconds\n", t_ser);

    free(a); free(b); free(res);
    return 0;
}

