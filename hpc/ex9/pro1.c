#include<stdio.h>
#include<omp.h>
#include<stdlib.h>
int main(){
   printf("-------Sum of all elements div by K in matrix------\n");
   int r,c,A[r][c],i,j;
   printf("Enter no.of rows:");
   scanf("%d", &r);
   printf("Enter no.of cols:");
   scanf("%d", &c);
   for( i=0; i<r; i++){
      for(j=0; j<c; j++){
	 scanf("%d", &A[i][j]);
      }
   }
   int k,sum=0;
   printf("Enter the value of K:");
   scanf("%d", &k);
   #pragma omp parallel for reduction (+:sum)
   for(i=0; i<r; i++){
      for(j=0; j<c; j++){
	 if (A[i][j] % k == 0){
	    sum += A[i][j];
	 }
      }
   }
   printf("Sum of all elements div by K in matrix is:%d\n",sum);
}

