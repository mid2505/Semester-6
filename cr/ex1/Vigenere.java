import java.util.*;

public class Vigenere{
        public static void main(String args[]){
                System.out.println("\n\n---Vigenere Cipher---\n\n");
                System.out.println("Encryption or Decryption? (Enter 0 for Encryption and 1 for Decryption)");
                Scanner inp = new Scanner(System.in);
		int mode = inp.nextInt();
		if(mode>1 || mode<0) {
			System.out.println("Invalid Choice");
			return;
		}
		if(mode == 0) System.out.println("Enter the Plain Text : ");
		else System.out.println("Enter the text to be Decrypted : ");
		inp.nextLine();
                String plainText = inp.nextLine().toUpperCase();
       	        System.out.println("Enter the Key : ");
                String key = inp.nextLine().toUpperCase();
       	        StringBuilder keyStream = new StringBuilder();
       	        if(plainText.length()>key.length()){
                        int x1 = plainText.length()/key.length();
                        int x2 = plainText.length()%key.length();
                        for(int i=0;i<x1;i++){
                                keyStream.append(key);
       	                }
                        for(int i=0;i<x2;i++){
                                keyStream.append(key.charAt(i));
                        }
                }
                else if(plainText.length()<key.length()){
                        for(int i=0;i<plainText.length();i++){
                                keyStream.append(key.charAt(i));
                        }
       	        }
                else keyStream.append(key);
                System.out.println("The Key Stream is : "+keyStream.toString());
                StringBuilder cipherText = new StringBuilder();
		if(mode == 0){
                  	for(int i=0;i<plainText.length();i++){
                                int x = (plainText.charAt(i) + keyStream.charAt(i))%26;
                                cipherText.append((char)(x+97));
                        }
                        System.out.println("\nThe Encrypted Cipher Text is : "+cipherText.toString());
		}
		else{
                        for(int i=0;i<plainText.length();i++){
                        	int x = ((plainText.charAt(i) - keyStream.charAt(i))+26)%26;
                	        cipherText.append((char)(x+97));
                        }
                        System.out.println("\nThe Decrypted Cipher Text is : "+cipherText.toString());
		}
        }
}
