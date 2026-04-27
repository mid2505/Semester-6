#include<stdio.h>
#include<stdlib.h>
#include<pthread.h>
void *great(void *arg){
   int id = *(int*) arg;
   printf("Hello from thread %d \n",id);
   pthread_exit(NULL);
}
int main(){
   phread_t threads
