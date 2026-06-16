import java.util.*;
class CricketPlayer{
  private String name;
  private int wickets;
  private int runs;
  private int matches;
  public CricketPlayer(String s, int w, int r, int m){
    this.name = s;
    this.wickets = w;
    this.runs = r;
    this.matches = m;
  }
  public String getName(){
    return name;
  }
  public int getWickets(){
    return wickets;
  }
  public int getRuns(){
    return runs;
  }
  public double avgRuns(){
    return runs/matches;
  }
  public double avgWickets(){
    return wickets/matches;
  }
} 
public class Main {
public static void displayPlayers(ArrayList<CricketPlayer> bw, ArrayList<CricketPlayer> bt) {
        for (CricketPlayer p : bw) {
            System.out.print(p.getName() + " ");
        }
        System.out.println(); // Move to the next line for batsmen
        
        for (CricketPlayer p : bt) {
            System.out.print(p.getName() + " ");
        }
        System.out.println(); // Newline at the end
    }
 public static void main(String[] args) {
    Scanner sc = new Scanner(System.in);
    CricketPlayer p1 = new CricketPlayer(sc.next(), sc.nextInt(), 
                                sc.nextInt(), sc.nextInt());
    CricketPlayer p2 = new CricketPlayer(sc.next(), sc.nextInt(), 
                                sc.nextInt(), sc.nextInt());
    CricketPlayer p3 = new CricketPlayer(sc.next(), sc.nextInt(), 
                                sc.nextInt(), sc.nextInt());
    CricketPlayer p4 = new CricketPlayer(sc.next(), sc.nextInt(), 
                                sc.nextInt(), sc.nextInt());

ArrayList<CricketPlayer> allPlayers = new ArrayList<>();
    allPlayers.add(p1);
    allPlayers.add(p2);
    allPlayers.add(p3);
    allPlayers.add(p4);
    
    ArrayList<CricketPlayer> bt = new ArrayList<>();
    ArrayList<CricketPlayer> bw = new ArrayList<>();
    
    for (CricketPlayer player : allPlayers) {
        if (player.avgRuns() > 25) {
            bt.add(player);
        }
        
        if (player.avgWickets() > 1) {
            bw.add(player);
        }
    }

 displayPlayers(bw, bt);
  }
}  
