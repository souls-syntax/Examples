import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.concurrent.atomic.AtomicInteger;

// --- Timer Task ---
// Runnable = a task that can be run on a thread
class TimerTask implements Runnable {
    private final String name;
    private final int durationSeconds;
    private final AtomicBoolean paused = new AtomicBoolean(false);
    private final AtomicBoolean stopped = new AtomicBoolean(false);
    private final AtomicInteger elapsed = new AtomicInteger(0);
    // AtomicInteger/AtomicBoolean -- thread safe, no need for synchronized on simple reads/writes

    public TimerTask(String name, int durationSeconds) {
        this.name = name;
        this.durationSeconds = durationSeconds;
    }

    public void pause()  { paused.set(true);  System.out.println("[" + name + "] Paused");  }
    public void resume() { paused.set(false); System.out.println("[" + name + "] Resumed"); }
    public void stop()   { stopped.set(true); System.out.println("[" + name + "] Stopped"); }
    public int getElapsed() { return elapsed.get(); }

    @Override
    public void run() {
        System.out.println("[" + name + "] Started");

        while (elapsed.get() < durationSeconds && !stopped.get()) {
            if (paused.get()) {
                // spin while paused, check every 100ms to avoid busy waiting
                try { Thread.sleep(100); } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();     // restore interrupted status
                    break;
                }
                continue;
            }

            try {
                Thread.sleep(1000);     // wait 1 second
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                break;
            }

            elapsed.incrementAndGet();
            System.out.printf("[%s] %d / %d seconds%n", name, elapsed.get(), durationSeconds);
        }

        if (!stopped.get()) System.out.println("[" + name + "] Done");
    }
}

// --- Timer Manager ---
class TimerManager {
    // ExecutorService manages a pool of threads, cleaner than raw Thread objects
    private final ExecutorService executor = Executors.newCachedThreadPool();
    // newCachedThreadPool -- creates threads on demand, reuses idle ones
    // alternative: newFixedThreadPool(n) if you want to cap concurrency

    private final ConcurrentHashMap<String, TimerTask> tasks = new ConcurrentHashMap<>();
    // ConcurrentHashMap -- thread safe map, no need to synchronize on access

    public void startTimer(String name, int durationSeconds) {
        TimerTask task = new TimerTask(name, durationSeconds);
        tasks.put(name, task);
        executor.submit(task);  // submit to thread pool, returns a Future if you need it
    }

    public void pauseTimer(String name)  { getTask(name).pause();  }
    public void resumeTimer(String name) { getTask(name).resume(); }
    public void stopTimer(String name)   { getTask(name).stop();   }

    public int getElapsed(String name) { return getTask(name).getElapsed(); }

    private TimerTask getTask(String name) {
        TimerTask task = tasks.get(name);
        if (task == null) throw new IllegalArgumentException("No timer named: " + name);
        return task;
    }

    public void shutdown() throws InterruptedException {
        executor.shutdown();                            // stop accepting new tasks
        executor.awaitTermination(5, TimeUnit.SECONDS); // wait for running tasks to finish
        System.out.println("Timer manager shut down");
    }
}

// --- Scheduled Timer (runs a task repeatedly on a fixed interval) ---
class ScheduledTimerExample {
    public static void run() throws InterruptedException {
        ScheduledExecutorService scheduler = Executors.newScheduledThreadPool(1);

        AtomicInteger count = new AtomicInteger(0);

        // scheduleAtFixedRate -- runs every 1s regardless of how long the task takes
        ScheduledFuture<?> future = scheduler.scheduleAtFixedRate(() -> {
            System.out.println("Tick: " + count.incrementAndGet());
        }, 0, 1, TimeUnit.SECONDS);
        // args: task, initial delay, period, time unit

        Thread.sleep(5000);     // let it run for 5 seconds
        future.cancel(false);   // false = don't interrupt if currently running
        scheduler.shutdown();
    }
}

// --- Main ---
public class Main {
    public static void main(String[] args) throws InterruptedException {
        TimerManager manager = new TimerManager();

        // start two timers concurrently
        manager.startTimer("A", 10);
        manager.startTimer("B", 8);

        Thread.sleep(3000);         // let them run for 3 seconds
        manager.pauseTimer("A");    // pause A

        Thread.sleep(2000);         // B keeps running, A is paused
        manager.resumeTimer("A");   // resume A

        Thread.sleep(2000);
        manager.stopTimer("B");     // force stop B early

        Thread.sleep(6000);         // let A finish naturally
        manager.shutdown();

        System.out.println("\n--- Scheduled Timer ---");
        ScheduledTimerExample.run();
    }
}
