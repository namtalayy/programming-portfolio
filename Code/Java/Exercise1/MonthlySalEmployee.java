package Exercise1;

public class MonthlySalEmployee extends Employee 
{

    private double Basicpay;
    private double Allowances;

    public void setBasicpay(double bp) 
    {
        Basicpay = bp;
    }

    public double getBasicpay() 
    {
        return Basicpay;
    }

    public void setAllowances(double al) 
    {
        Allowances = al;
    }

    public double getAllowances() 
    {
        return Allowances;
    }

    @Override
    public void getdata() 
    {
        super.getdata();

        System.out.print("Enter basic pay: ");
        Basicpay = input.nextDouble();

        System.out.print("Enter Allowance: ");
        Allowances = input.nextDouble();

        input.nextLine();
    }

    @Override
    public void displayinfo() 
    {
        super.displayinfo();

        System.out.println("Basic pay: " + Basicpay);
        System.out.println("Allowance: " + Allowances);
    }

    public boolean SearchSalEmp(String name) 
    {
        return getName().equals(name);
    }
}
