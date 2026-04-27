import java.util.*;
public static void main(String args[]){
   Scanner sc=new Scanner(System.in);
   System.out.println("enter text");
   String in=sc.nextLine();
   int key=10;
   for(char ch:in.toCharArray()){
      ch+=key;
      if(ch>=90 || ch>=122){
	 ch-=26;

