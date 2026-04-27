#include<stdio.h>
#include<string.h>
#include<ctype.h>
#include<mpi.h>
#define MAX 100
int is_Palindrome(char str[])
{
	int i=0,j=strlen(str)-1;
	while(i<j)
	{
		if(str[i]!=str[j])
			return 0;
		i++;
		j--;
	}
	return 1;
}
void to_upper(char* msg)
{
	int i,j=0;
	for(i=0;i<strlen(msg);i++)
	{
		msg[i]=toupper(msg[j]);
		j++;
	}
}
int main()
{
	int rank,size;
	const char arr[3][50]={"melt","level","piece"};
	char msg[MAX];
	MPI_Status status;
	MPI_Init(NULL,NULL);
	MPI_Comm_rank(MPI_COMM_WORLD, &rank);
        MPI_Comm_size(MPI_COMM_WORLD,&size);
        if(rank!=0)
	{
		if(rank%2!=0){
			MPI_Send(arr[rank-1],strlen(arr[rank-1])+1,MPI_CHAR,0,1,MPI_COMM_WORLD);
		}
		else{
			MPI_Send(arr[rank-1],strlen(arr[rank-1])+1,MPI_CHAR,0,2,MPI_COMM_WORLD);
		}
	}
	else
	{
	      for(int i=1;i<size;i++){
                       MPI_Recv(msg, MAX, MPI_CHAR, i, MPI_ANY_TAG, MPI_COMM_WORLD, &status);
		       if(strlen(msg)!=0){
                       if(status.MPI_TAG == 1){
                                   to_upper(msg);
			           printf("From process with rank %d (odd) : %s\n",status.MPI_SOURCE,msg);	   
                       }
                       else if(status.MPI_TAG == 2){
                                  printf("From process with rank %d (even) :%s -> %s\n",status.MPI_SOURCE,msg,is_Palindrome(msg)?"Palindrome\n":"Not Palindrome\n");
                       }}
		       else
			       printf("Extra process with rank %d with empty message\n",status.MPI_SOURCE);
             }
       }
       MPI_Finalize();
       return 0;
}
