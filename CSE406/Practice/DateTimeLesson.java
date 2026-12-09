
import java.util.*;
import java.time.*;

class DateTimeLesson{
    public static void main(String[] args){
        // LocalTime: Represents a time without a date or time zone.
        // LocalDate: Represents a date without a time zone.
        // System.out.println("======================================================================================LocalDate Methods: ");
        // LocalDate today = LocalDate.now();
        // System.out.println(today);

        // LocalDate lastMonth = today.minusMonths(2);
        // System.out.println(lastMonth);

        // LocalDate custom = LocalDate.of(2004,10,17);
        // System.out.println(custom);

        // int custDay = custom.getDayOfMonth();
        // int custMonth = custom.getMonthValue();
        // int custYear = custom.getYear();

        // int toDay = today.getDayOfMonth();
        // int toMonth = today.getMonthValue();
        // int toYear = today.getYear();

        // int totalDay = toDay-custDay;
        // int totalMonth = toMonth-custMonth;
        // int totalYear = toYear-custYear;

        // System.out.println("Age is : "+Math.abs(totalYear)+" Years "+Math.abs(totalMonth)+" Months "+Math.abs(totalDay)+" Days");

        // System.out.println(today.isAfter(custom));

        // System.out.println("==================================================================LocalDateTime Methods:===================================================================== ");

        // LocalDateTime: Represents a date and time without a time zone.
        // LocalDateTime rightNow = LocalDateTime.now();
        // System.out.println(rightNow);

        // LocalDateTime custom2 = LocalDateTime.of(2004,10,17,00,59);
        // System.out.println(custom2);


        System.out.println("==================================================================ZonedDateTime Methods:===================================================================== ");

        // ZonedDateTime: Represents a date and time with a time zone.
        // ZonedDateTime today2 = ZonedDateTime.now();
        // System.out.println(today2);

        // Set<String> avl = ZoneId.getAvailableZoneIds();

        // avl.forEach(System.out::println);

        // Instant: Represents an instaneous point on the timeline, typically used for machine timestamps.

        // long currentMilli = System.currentTimeMillis();  
        // System.out.println(currentMilli);
        // Instant now = Instant.now();
        // System.out.println(now);


        // Duration: Represents a duration between the two points of time with nano seconds of precision.
        // Period: Represents a period of time between two dates.
        // DateTimeFormatter: Formats and parses dates and times.

        String Date = "17/10/2004";
        DateTimeFormatter myFormat = DateTimeFormatter.ofPattern("dd/MM/yyyy");
        LocalDate localDate = LocalDate.parse(Date, myFormat);
        System.out.println(localDate);
        // y = year
        // M = month
        // d = day
        // H = hour
        // m = minute
        // s = second
        // S= millisecond
        // 
    }
}