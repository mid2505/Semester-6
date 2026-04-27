// head.h — unchanged core logic + optional print for m < 5
#include<stdio.h>
#include<stdlib.h>
#include<unistd.h>
#include<time.h>

void add(int *a, int *b, int *c, int m, int n){
	for(int i=0;i<m*n;i++){
		c[i] = a[i] + b[i];
	}
	if (m < 5 && n < 5) {
		printf("Result (A + B):\n");
		for(int i=0; i<m; i++){
			for(int j=0; j<n; j++){
				printf("%d\t", c[i*n+j]);
			}
			printf("\n");
		}
	}
}

void sub(int *a, int *b, int *c, int m, int n){
        for(int i=0;i<m*n;i++){
                c[i] = a[i] - b[i];
        }
	if (m < 5 && n < 5) {
		printf("Result (A - B):\n");
		for(int i=0; i<m; i++){
			for(int j=0; j<n; j++){
				printf("%d\t", c[i*n+j]);
			}
			printf("\n");
		}
	}
}

void mul(int *a, int *b, int *c, int m, int n, int p){
	for(int i=0;i<m;i++){
		for(int j=0;j<p;j++){
			c[i*p+j] = 0;
			for(int k=0;k<n;k++){
				c[i*p+j] += a[i*n+k] * b[k*p+j];
			}
		}
	}
	if (m < 5 && p < 5) {
		printf("Result (A × B):\n");
		for(int i=0; i<m; i++){
			for(int j=0; j<p; j++){
				printf("%d\t", c[i*p+j]);
			}
			printf("\n");
		}
	}
}

void trans(int *a, int *b, int m, int n){
	int x = 0;
	for(int i=0;i<m;i++){
		int temp = i;
		b[x++] = a[temp];
		for(int j=0;j<n-1;j++){
			b[x++] = a[temp+n];
			temp+=n;
		}
	}
	if (m < 5 && n < 5) {
		printf("Result (Transpose of A):\n");
		for(int i=0; i<n; i++){
			for(int j=0; j<m; j++){
				printf("%d\t", b[i*m+j]);
			}
			printf("\n");
		}
	}
}

double calctime(struct timespec t1, struct timespec t2){
	return (t2.tv_sec - t1.tv_sec) + (t2.tv_nsec - t1.tv_nsec)/1e9;
}
