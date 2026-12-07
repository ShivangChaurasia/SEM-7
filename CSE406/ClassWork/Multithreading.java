// // Write a Java Program to create a thread by extending the thread class. The thread should display numbers from 1 to 10, along with the thread name.

// class MyThread extends Thread {
//     public MyThread() {
//         super();
//     }

//     public MyThread(String name) {
//         super(name);
//     }

//     @Override
//     public void run() {
//         for (int i = 1; i <= 10; i++) {
//             System.out.println(getName() + " - Number: " + i);
//             try {
//                 Thread.sleep(500);
//             } catch (InterruptedException e) {
//                 System.out.println(getName() + " interrupted: " + e.getMessage());
//             }
//         }
//     }
// }


// // Executing Multiple Threads: Write Java Program to create threads named Thread1, Thread2, and Thread3. Each thread should print its name along with
// // the number from 1 to 5. 

// class MyThread2 extends Thread {
//     public MyThread2() {
//         super();
//     }
//     public MyThread2(String name) {
//         super(name);
//     }

//     @Override
//     public void run() {
//         for (int i = 1; i <= 5; i++) {
//             System.out.println(getName() + " - Number: " + i);
//             try {
//                 Thread.sleep(500);
//             } catch (InterruptedException e) {
//                 System.out.println(getName() + " interrupted: " + e.getMessage());
//             }
//         }
//     }
// }

// // Creating a Thread by implementing Runnable interface:
// // Write a Java Program to create a thread by implementing the Runnable interface. The thread should display numbers from 1 to 10, along with the thread name.
// class MyThread3 implements Runnable {
//     @Override
//     public void run() {
//         for (int i = 1; i <= 10; i++) {
//             System.out.println(Thread.currentThread().getName() + " - Number: " + i);
//             try {
//                 Thread.sleep(500);
//             } catch (InterruptedException e) {
//                 System.out.println(Thread.currentThread().getName() + " interrupted: " + e.getMessage());
//             }
//         }
//     }
// }


// Using Sleep() Method: Write Java program to create a thread that prints numbers from 1 to 5 with a delay of one second between each number using the sleep() method.
class MyThread4 extends Thread {
    public MyThread4() {
        super();
    }

    public MyThread4(String name) {
        super(name);
    }

    @Override 
    public void run() {
        for (int i = 300; i >=0; i--) {
            System.out.println("Seconds: " + i);
            try {
                Thread.sleep(1000); // 1000 ms = 1 second delay
            } catch (InterruptedException e) {
                System.out.println(e.getMessage());
            }
        }
    }
}  
 


public class Multithreading {
    public static void main(String[] args) {
        // MyThread2 t1 = new MyThread2("Thread1");
        // MyThread2 t2 = new MyThread2("Thread2");
        // MyThread2 t3 = new MyThread2("Thread3");
        MyThread4 t4 = new MyThread4();

        // t1.start();
        // t2.start();
        // t3.start();
        t4.start();


    }
}
