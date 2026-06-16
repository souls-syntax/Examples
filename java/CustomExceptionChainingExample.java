import java.util.*;
//define user defined exception InvalidInputEx
class InvalidInputEx extends Exception {
    /**
     * Constructs a new InvalidInputEx with a specified message and cause.
     * @param message The detail message.
     * @param cause The original exception that was caught (the cause).
     */
    public InvalidInputEx(String message, Throwable cause) {
        // Pass the message and cause to the parent Exception constructor
        super(message, cause);
    }
}


class IntList {
    
    private int[] internalArray;

    public IntList() {
        this.internalArray = new int[5];
    }

    public void set_value(int index, int value) throws InvalidInputEx {
        try {
            this.internalArray[index] = value;
        } catch (ArrayIndexOutOfBoundsException e) {
            throw new InvalidInputEx("invalid index input", e);
        }
    }

  
    public int[] getArray() {
        return this.internalArray;
    }
}


//define the class IntList with 

//instance variable of int[]

//and methods set_value, getArray()
class FClass{
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        IntList ilist = new IntList();
        try {
            for(int i = 0; i < 5; i++) {			
                int n = sc.nextInt();
                int m = sc.nextInt();
                ilist.set_value(n, m);
            }
        }
        catch(InvalidInputEx e) {
            System.out.println(e.getMessage());
            Throwable ori = e.getCause();
            System.out.println(ori.getMessage());
        }	
        int[] i_arr = ilist.getArray();
        for(int i = 0; i < i_arr.length; i++)
            System.out.print(i_arr[i] + " ");
    }
}
