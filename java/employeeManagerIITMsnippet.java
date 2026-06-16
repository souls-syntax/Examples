// --- Custom Exceptions ---
class InvalidSalaryException extends Exception {
    public InvalidSalaryException(String message) {
        super(message);
    }
}

class EmployeeNotFoundException extends Exception {
    public EmployeeNotFoundException(String message) {
        super(message);
    }
}

// --- Base Class ---
abstract class Employee {
    private String id;
    private String name;
    private double baseSalary;

    public Employee(String id, String name, double baseSalary) throws InvalidSalaryException {
        if (baseSalary < 0) throw new InvalidSalaryException("Salary cannot be negative: " + baseSalary);
        this.id = id;
        this.name = name;
        this.baseSalary = baseSalary;
    }

    public String getId() { return id; }
    public String getName() { return name; }
    public double getBaseSalary() { return baseSalary; }

    public void setSalary(double salary) throws InvalidSalaryException {
        if (salary < 0) throw new InvalidSalaryException("Salary cannot be negative: " + salary);
        this.baseSalary = salary;
    }

    // subclasses must define how bonus is calculated
    public abstract double calculateBonus();

    public double totalCompensation() {
        return baseSalary + calculateBonus();
    }

    @Override
    public String toString() {
        return String.format("[%s] %s | Base: %.2f | Bonus: %.2f | Total: %.2f",
            id, name, baseSalary, calculateBonus(), totalCompensation());
    }
}

// --- Subclasses ---
class FullTimeEmployee extends Employee {
    private double bonusRate;   // e.g. 0.2 = 20% of base salary

    public FullTimeEmployee(String id, String name, double baseSalary, double bonusRate)
            throws InvalidSalaryException {
        super(id, name, baseSalary);
        this.bonusRate = bonusRate;
    }

    @Override
    public double calculateBonus() {
        return getBaseSalary() * bonusRate;
    }
}

class ContractEmployee extends Employee {
    private int hoursWorked;
    private double hourlyBonus;

    public ContractEmployee(String id, String name, double baseSalary, int hoursWorked, double hourlyBonus)
            throws InvalidSalaryException {
        super(id, name, baseSalary);
        this.hoursWorked = hoursWorked;
        this.hourlyBonus = hourlyBonus;
    }

    @Override
    public double calculateBonus() {
        return hoursWorked * hourlyBonus;   // bonus based on hours worked
    }
}

class Manager extends FullTimeEmployee {
    private int teamSize;
    private static final double TEAM_BONUS_PER_HEAD = 500.0;

    public Manager(String id, String name, double baseSalary, double bonusRate, int teamSize)
            throws InvalidSalaryException {
        super(id, name, baseSalary, bonusRate);
        this.teamSize = teamSize;
    }

    @Override
    public double calculateBonus() {
        // managers get their own bonus + bonus per team member
        return super.calculateBonus() + (teamSize * TEAM_BONUS_PER_HEAD);
    }
}

// --- Manager Class ---
import java.util.*;

class EmployeeManager {
    private Map<String, Employee> employees = new HashMap<>();

    public void addEmployee(Employee e) {
        employees.put(e.getId(), e);
        System.out.println("Added: " + e.getName());
    }

    public Employee getEmployee(String id) throws EmployeeNotFoundException {
        Employee e = employees.get(id);
        if (e == null) throw new EmployeeNotFoundException("No employee with id: " + id);
        return e;
    }

    public void removeEmployee(String id) throws EmployeeNotFoundException {
        if (!employees.containsKey(id)) throw new EmployeeNotFoundException("No employee with id: " + id);
        employees.remove(id);
        System.out.println("Removed employee: " + id);
    }

    public void giveRaise(String id, double amount) throws EmployeeNotFoundException, InvalidSalaryException {
        Employee e = getEmployee(id);
        e.setSalary(e.getBaseSalary() + amount);
        System.out.println("Raise applied to: " + e.getName());
    }

    public void printAll() {
        if (employees.isEmpty()) {
            System.out.println("No employees.");
            return;
        }
        employees.values().forEach(System.out::println);
    }

    public double totalPayroll() {
        return employees.values().stream()
            .mapToDouble(Employee::totalCompensation)
            .sum();
    }

    public Optional<Employee> highestPaid() {
        return employees.values().stream()
            .max(Comparator.comparingDouble(Employee::totalCompensation));
    }
}

// --- Main ---
public class Main {
    public static void main(String[] args) {
        EmployeeManager manager = new EmployeeManager();

        try {
            manager.addEmployee(new FullTimeEmployee("E001", "Alice", 60000, 0.2));
            manager.addEmployee(new ContractEmployee("E002", "Bob", 40000, 120, 25.0));
            manager.addEmployee(new Manager("E003", "Carol", 90000, 0.3, 8));

            manager.printAll();

            System.out.println("\nTotal payroll: " + manager.totalPayroll());
            manager.highestPaid().ifPresent(e -> System.out.println("Highest paid: " + e.getName()));

            manager.giveRaise("E001", 5000);
            manager.getEmployee("E001");

            // trigger EmployeeNotFoundException
            manager.getEmployee("E999");

        } catch (InvalidSalaryException e) {
            System.err.println("Salary error: " + e.getMessage());
        } catch (EmployeeNotFoundException e) {
            System.err.println("Lookup error: " + e.getMessage());
        }

        // trigger InvalidSalaryException
        try {
            manager.addEmployee(new FullTimeEmployee("E004", "Dave", -5000, 0.1));
        } catch (InvalidSalaryException e) {
            System.err.println("Caught bad salary: " + e.getMessage());
        }
    }
}
