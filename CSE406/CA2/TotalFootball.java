import java.util.concurrent.ForkJoinPool;
import java.util.concurrent.RecursiveTask;

public class TotalFootball extends RecursiveTask<Long> {
    private static final int THRESHOLD = 500;

    private final int[] visitors;
    private final int start;
    private final int end;

    public TotalFootball(int[] visitors, int start, int end) {
        this.visitors = visitors;
        this.start = start;
        this.end = end;
    }
    @Override
    protected Long compute() {
        int length = end - start;
        if (length <= THRESHOLD) {
            long sum = 0;
            for (int i = start; i < end; i++) {
                sum += visitors[i];
            }
            return sum;
        }

        int mid = start + length / 2;
        TotalFootball leftTask = new TotalFootball(visitors, start, mid);
        TotalFootball rightTask = new TotalFootball(visitors, mid, end);

        leftTask.fork();
        long rightResult = rightTask.compute();
        long leftResult = leftTask.join();

        return leftResult + rightResult;
    }

    public static void main(String[] args) {
        int[] visitors = new int[4000];
        for (int i = 0; i < visitors.length; i++) {
            visitors[i] = i + 1;
        }
        

        ForkJoinPool pool = new ForkJoinPool();
        try {
            TotalFootball task = new TotalFootball(visitors, 0, visitors.length);
            long totalVisitors = pool.invoke(task);
            System.out.println("Total number of visitors: " + totalVisitors);
        } finally {
            pool.shutdown();
        }
    }
}
