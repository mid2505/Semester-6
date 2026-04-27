#include <mpi.h>
#include <stdio.h>
int main(){
    int size;
    int rank;
    MPI_Init(NULL, NULL);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);
    printf("Hello from process %d\n", rank);   
    MPI_Finalize();
    return 0;
}
