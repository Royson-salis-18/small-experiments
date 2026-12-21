import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class MultiThreadedWebScraper {
    private static final String[] URLS = {
        "https://www.google.com",
        "https://www.wikipedia.org",
        "https://www.github.com",
        "https://www.stackoverflow.com"
    };

    public static void main(String[] args) {
        ExecutorService executor = Executors.newFixedThreadPool(4); // 4 threads for parallel execution

        for (String url : URLS) {
            executor.submit(() -> fetchTitle(url));
        }

        executor.shutdown();
    }

    private static void fetchTitle(String url) {
        try {
            Document doc = Jsoup.connect(url).get();
            String title = doc.title();
            System.out.println("Title of " + url + " => " + title);
        } catch (Exception e) {
            System.out.println("Failed to fetch " + url + " : " + e.getMessage());
        }
    }
}
