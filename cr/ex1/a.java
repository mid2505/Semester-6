import java.lang.*; 

public class a {
    public static void main(String[] args) {
        String str = "suryapandian";
	int key = 10;
	StringBuilder s = new StringBuilder();
	for(char ch : str.toCharArray()){
		s.append((char)(((int)ch)+key));
	}
	System.out.println("\nThe encrypted string is -> "+s.toString());
    }
}

