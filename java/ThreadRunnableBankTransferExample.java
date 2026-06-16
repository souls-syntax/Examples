1    class Account implements Runnable{
2        private int balance;
3        final int TRANSFER_AMT = 200;
4        public int getBalance() {
5               return balance;
6        }
7        public void setBalance(int amt) {
8              balance = amt;
9        }
10      public int getAmountTransfer() {
11             return TRANSFER_AMT;
12      }
13      public void run() {
14      }
15   }
16   class SourceAccount extends Account{
17        public SourceAccount(int amt) {
18              setBalance(amt);
19        }
20        public void run() {
21              setBalance(getBalance()-getAmountTransfer());
22        }
23    }
24   class TargetAccount extends Account{
25        public TargetAccount(int amt) {
26              setBalance(amt);
27        }
28        public void run() {
29              setBalance(getBalance()+getAmountTransfer());
30        }
31    }
32    public class BankTransfer {
33        public void transfer(SourceAccount src, TargetAccount tgt) {
34              Thread t1 = new Thread(src);
35              Thread t2 = new Thread(tgt);
36              t1.start();
37              t2.start();
38        }
39        public static void main(String[] args) {
40               Account A = new SourceAccount(1000);
41               Account B = new TargetAccount(500);
42               BankTransfer bt = new BankTransfer();
43               bt.transfer((SourceAccount)A, (TargetAccount)B);
44               System.out.println(A.getBalance()+" "+B.getBalance());
45        }
46    }
