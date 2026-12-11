import java.time.Duration;
import java.time.LocalDate;
import java.time.LocalTime;
import java.util.Locale;

public class CafeteriaSystem {

    // a. Thread by extending Thread class using anonymous inner class
    public static void processOrder() throws InterruptedException {
        System.out.println("--- Part (a) ---");
        Thread orderThread = new Thread() {
            @Override
            public void run() {
                System.out.println("Cafeteria order processed by " + getName());
            }
        };
        orderThread.setName("Order-1");
        orderThread.start();
        orderThread.join();
    }

    // b. Two threads ensuring "Serving" is always printed only after "Cooking"
    public static void cookAndServe() throws InterruptedException {
        System.out.println("\n--- Part (b) ---");
        Thread cookingThread = new Thread(() -> {
            System.out.println("Cooking");
        });
        Thread servingThread = new Thread(() -> {
            try {
                cookingThread.join();
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
            System.out.println("Serving");
        });
        cookingThread.start();
        servingThread.start();
        servingThread.join();
    }

    // c. Locale object for Brazil ("pt", "BR")
    public static void configureBrazilLocale() {
        System.out.println("\n--- Part (c) ---");
        Locale brazilLocale = new Locale("pt", "BR");
        System.out.println("Display Language: " + brazilLocale.getDisplayLanguage());
        System.out.println("Display Country: " + brazilLocale.getDisplayCountry());
        System.out.println("Display Name: " + brazilLocale.getDisplayName());
        Locale.setDefault(brazilLocale);
        System.out.println("Default Locale: " + Locale.getDefault());
    }

    // d. Opening hours (08:00 to 20:30) as Duration
    public static void printOpeningDuration() {
        System.out.println("\n--- Part (d) ---");
        LocalTime openTime = LocalTime.of(8, 0);
        LocalTime closeTime = LocalTime.of(20, 30);
        Duration openingHours = Duration.between(openTime, closeTime);
        long hours = openingHours.toHours();
        long minutes = openingHours.toMinutesPart();
        System.out.println("open for " + hours + " hours " + minutes + " minutes");
    }

    // e. Check whether registration was done after deadline
    public static void checkLateRegistration() {
        System.out.println("\n--- Part (e) ---");
        LocalDate deadline = LocalDate.of(2026, 12, 20);
        LocalDate registration = LocalDate.of(2026, 12, 22);

        boolean late = registration.isAfter(deadline);
        System.out.println("Late registration: " + late);
    }

    public static void main(String[] args) throws InterruptedException {
        processOrder();
        cookAndServe();
        configureBrazilLocale();
        printOpeningDuration();
        checkLateRegistration();
    }
}
