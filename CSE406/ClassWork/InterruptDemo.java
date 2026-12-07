public class InterruptDemo {
    public static void main(String[] args) throws Exception {
        Thread t = new Thread(()->{
            try{
                Thread.sleep(10_000);
                System.out.println("Woke up Normally");
            }catch (InterruptedException e){
                System.out.println("Errorrr!!!!!!!!!");

            }
        });
    }
}


