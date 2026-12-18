package Exercise1;
import java.util.Scanner;

public class Employee 
{
    protected static Scanner input = new Scanner(System.in);

    private String Name;
    private int Id;
    private String Qualification;
    
    public Employee()
    {
    }

    public void setName(String n)
    {
        Name = n;
    }

    public String getName()
    {
        return Name;
    }

    public void setId(int i)
    {
        Id = i;
    }

    public int getId()
    {
        return Id;
    }

    public void setQualification(String q)
    {
        Qualification = q;
    }

    public String getQualification()
    {
        return Qualification;
    }

    public void displayinfo()
    {
        System.out.println("Name: " + Name);
        System.out.println("Id: " + Id);
        System.out.println("Qualification: " + Qualification);
    }

    public void getdata()
    {
        System.out.print("Enter name: ");
        Name = input.nextLine();
        System.out.print("Enter id: ");
        Id = input.nextInt();
        input.nextLine();
        System.out.print("Enter qualification: ");
        Qualification = input.nextLine();
    }
}
