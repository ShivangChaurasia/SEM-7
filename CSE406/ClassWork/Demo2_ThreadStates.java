public class Demo2_ThreadStates {
    public static void main(String[] args){
      Thread  t = new Thread(()->{
            try{
                Thread.sleep(300);
            }catch(InterruptedException e){

            }
            System.out.println("Job Done!!");
      });
    }
    
}

