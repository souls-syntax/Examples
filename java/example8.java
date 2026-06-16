class ATM implements Runnable{
    private String name;
    static double balance = 100.0;
    public ATM(String name){
        this.name = name;
    }
    public void deposit(double a){
        balance = balance + a;
    }
    public void withdraw(double a){
        balance = balance - a;
    }
    public void displayBalance(){
        System.out.println(balance);
    }
    public void run(){
        if(name.equals("deposit")){
             deposit(100);
             displayBalance();
        }
        if(name.equals("withdraw")){
              withdraw(200);
              displayBalance();
        }
    }
}
public class cardUser {
    public static void main(String[] args) {
         ATM m1 = new ATM("deposit");
         ATM m2 = new ATM("withdraw");
        Thread t1 = new Thread(m1);
        Thread t2 = new Thread(m2);
        t1.start();
        t2.start();
    }
}
