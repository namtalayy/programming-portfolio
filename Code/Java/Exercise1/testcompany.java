package Exercise1;

public class testcompany 
{
    public static void main(String[] args)
    {
        Company c = new Company();

        // ask how many employees to enter (the company holds at most 5)
        System.out.print("Enter number of employees (1-5): ");
        int n = Employee.input.nextInt();
        Employee.input.nextLine();

        while (n < 1 || n > 5)
        {
            System.out.print("Please enter a number between 1 and 5: ");
            n = Employee.input.nextInt();
            Employee.input.nextLine();
        }

        // read each employee and add to the company
        for (int i = 1; i <= n; i++)
        {
            System.out.println();
            System.out.println("Employee " + i + " of " + n);

            MonthlySalEmployee e = new MonthlySalEmployee();
            e.getdata();
            c.addMonEmp(e);
        }

        System.out.println();
        System.out.println("===== Employee List =====");
        c.displayEmpList();
    }
}