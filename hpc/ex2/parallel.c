// parallel_fork.c
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/ipc.h>
#include <sys/shm.h>
#include <sys/wait.h>
#include <time.h>
#include "head.h"

int main() {
    int m;
    printf("Enter a Dimension : ");
    scanf("%d", &m);

    int m1 = m * m;

    // Shared memory: a[m1], b[m1], c[m1], + 4 double slots for per-op times
    size_t sz = 3 * m1 * sizeof(int) + 4 * sizeof(double);
    int sid = shmget(IPC_PRIVATE, sz, IPC_CREAT | 0666);
    void *mem = shmat(sid, 0, 0);

    int *a = (int *)mem;
    int *b = a + m1;
    int *c = b + m1;
    double *times = (double *)(c + m1); // times[0]=add, [1]=sub, [2]=mul, [3]=trans

    srand(time(NULL));
    for (int i = 0; i < m1; i++) {
        a[i] = 10 + rand() % 90;
        b[i] = 10 + rand() % 90;
    }

    struct timespec t1, t2;
    clock_gettime(CLOCK_MONOTONIC, &t1);

    // Fork 4 children — one per operation
    pid_t pids[4];
    for (int op = 0; op < 4; op++) {
        pids[op] = fork();
        if (pids[op] == 0) {
            struct timespec st, en;
            clock_gettime(CLOCK_MONOTONIC, &st);

            switch (op) {
                case 0: add(a, b, c, m, m); break;
                case 1: sub(a, b, c, m, m); break;
                case 2: mul(a, b, c, m, m, m); break;
                case 3: trans(a, c, m, m); break;
            }

            clock_gettime(CLOCK_MONOTONIC, &en);
            times[op] = calctime(st, en);
            exit(0);
        }
    }

    // Wait for all
    for (int i = 0; i < 4; i++) {
        wait(NULL);
    }

    clock_gettime(CLOCK_MONOTONIC, &t2);
    double t_par = 0;
    for (int i = 0; i < 4; i++) {
        if (times[i] > t_par) t_par = times[i];
    }

    printf("Parallel (fork) Execution Time -> %lf\n", t_par);

    shmdt(mem);
    shmctl(sid, IPC_RMID, NULL);
    return 0;
}
