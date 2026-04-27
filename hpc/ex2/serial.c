#include<stdio.h>
#include "head.h"

int main(){
	int m;
	printf("Enter a Dimension : ");
	scanf("%d",&m);

	int m1 = m*m;
	
	int *a = (int *)malloc(sizeof(int)*m1);
	int *b = (int *)malloc(sizeof(int)*m1);
	int *c = (int *)malloc(sizeof(int)*m1);

	srand(time(0));
	for(int i=0;i<m1;i++){
		a[i] = 10 + rand()%90;
		b[i] = 10 + rand()%90;
	}
	
	struct timespec t1,t2;

	clock_gettime(CLOCK_MONOTONIC,&t1);
	
	add(a,b,c,m,m);
	sub(a,b,c,m,m);
	mul(a,b,c,m,m,m);
	trans(a,c,m,m);
	
	clock_gettime(CLOCK_MONOTONIC, &t2);

	printf("Serial Execution Time -> %lf",calctime(t1,t2));
	return 0;
}
