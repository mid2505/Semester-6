#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/shm.h>
#include <sys/wait.h>
#include <time.h>

int main() {
    int m, n, p, i, j, k;
    FILE *fp = fopen("input.txt", "r");
    if (!fp) { perror("File opening failed"); return 1; }

    fscanf(fp, "%d %d %d", &m, &n, &p);

    // Shared memory for matrices and results
    int sid = shmget(IPC_PRIVATE, (m*n + n*p + m*p) * sizeof(int), IPC_CREAT | 0666);
    int *mem = shmat(sid, 0, 0);
    
    // Shared memory for timing each process
    int tid = shmget(IPC_PRIVATE, m * sizeof(double), IPC_CREAT | 0666);
    double *tmem = shmat(tid, 0, 0);

    int *a = mem;
    int *b = mem + m*n;
    int *rp = b + n*p;

    for(i=0; i<m*n; i++) fscanf(fp, "%d", &a[i]);
    for(i=0; i<n*p; i++) fscanf(fp, "%d", &b[i]);
    fclose(fp);

    for(i=0; i<m; i++) {
        if(fork() == 0) {
            struct timespec st, en;
            clock_gettime(CLOCK_MONOTONIC, &st);

            for(j=0; j<p; j++) {
                rp[i*p+j] = 0;
                for(k=0; k<n; k++) {
                    rp[i*p+j] += a[i*n+k] * b[k*p+j];
                }
            }

            clock_gettime(CLOCK_MONOTONIC, &en);
            tmem[i] = (en.tv_sec - st.tv_sec) + (en.tv_nsec - st.tv_nsec) / 1e9;
            exit(0);
        }
    }

    for(i=0; i<m; i++) wait(NULL);

    double t_par = 0;
    for(i=0; i<m; i++) {
        if(t_par < tmem[i]) t_par = tmem[i]; // Parallel time is the time of the slowest process
    }

    printf("Parallel Execution Time: %lf seconds\n", t_par);

    shmdt(mem); shmdt(tmem);
    shmctl(sid, IPC_RMID, NULL); shmctl(tid, IPC_RMID, NULL);
    return 0;
}
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/shm.h>
#include <sys/wait.h>
#include <time.h>

int main() {
    int m, n, p, i, j, k;
    FILE *fp = fopen("input.txt", "r");
    if (!fp) { perror("File opening failed"); return 1; }

    fscanf(fp, "%d %d %d", &m, &n, &p);

    // Shared memory for matrices and results
    int sid = shmget(IPC_PRIVATE, (m*n + n*p + m*p) * sizeof(int), IPC_CREAT | 0666);
    int *mem = shmat(sid, 0, 0);
    
    // Shared memory for timing each process
    int tid = shmget(IPC_PRIVATE, m * sizeof(double), IPC_CREAT | 0666);
    double *tmem = shmat(tid, 0, 0);

    int *a = mem;
    int *b = mem + m*n;
    int *rp = b + n*p;

    for(i=0; i<m*n; i++) fscanf(fp, "%d", &a[i]);
    for(i=0; i<n*p; i++) fscanf(fp, "%d", &b[i]);
    fclose(fp);

    for(i=0; i<m; i++) {
        if(fork() == 0) {
            struct timespec st, en;
            clock_gettime(CLOCK_MONOTONIC, &st);

            for(j=0; j<p; j++) {
                rp[i*p+j] = 0;
                for(k=0; k<n; k++) {
                    rp[i*p+j] += a[i*n+k] * b[k*p+j];
                }
            }

            clock_gettime(CLOCK_MONOTONIC, &en);
            tmem[i] = (en.tv_sec - st.tv_sec) + (en.tv_nsec - st.tv_nsec) / 1e9;
            exit(0);
        }
    }

    for(i=0; i<m; i++) wait(NULL);

    double t_par = 0;
    for(i=0; i<m; i++) {
        if(t_par < tmem[i]) t_par = tmem[i]; // Parallel time is the time of the slowest process
    }

    printf("Parallel Execution Time: %lf seconds\n", t_par);

    shmdt(mem); shmdt(tmem);
    shmctl(sid, IPC_RMID, NULL); shmctl(tid, IPC_RMID, NULL);
    return 0;
}

