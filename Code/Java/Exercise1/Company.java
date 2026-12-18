package Exercise1;

public class Company 
{
    private MonthlySalEmployee[] arr1 = new MonthlySalEmployee[5];

    private int count = 0;

    public void addMonEmp(MonthlySalEmployee a) 
    {
        if (count < 5) 
        {
            arr1[count] = a;
            count++;
        } 
        else 
        {
            System.out.println("Employee list is full!");
        }
    }

    public void displayEmpList() 
    {
        for (int i = 0; i < count; i++) 
        {
            arr1[i].displayinfo();
        }
    }
}
