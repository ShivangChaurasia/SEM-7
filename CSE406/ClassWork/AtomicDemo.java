import java.util.concurrent.atomic.AtomicInteger;

public class AtomicDemo {
    static int unsafe = 0;
    static AtomicInteger safe = new AtomicInteger(0);

    public static void main(String[] args) throws Exception {
        Thread[] threads = new Thread[4];

        for (int i = 0; i < 4; i++) {
            threads[i] = new Thread(() -> {
                for (int j = 0; j < 100_000; j++) {
                    unsafe++;
                    safe.incrementAndGet();
                }
            });
            threads[i].start();
        }

        for (Thread t : threads) {
            t.join();
        }

        System.out.println("Expected count: " + (4 * 100_000));
        System.out.println("Plain int (unsafe): " + unsafe + " (loses updates due to race condition)");
        System.out.println("AtomicInteger (safe): " + safe.get() + " (no updates lost)");
    }
}


