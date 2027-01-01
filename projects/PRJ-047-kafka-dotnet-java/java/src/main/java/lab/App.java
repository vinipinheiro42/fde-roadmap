package lab;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@SpringBootApplication
public class App {
    public static void main(String[] args) {
        if (args.length > 0 && args[0].equals("--consume")) {
            Consumer.consume();
            return;
        }
        SpringApplication.run(App.class, args);
    }
}

@RestController
class Health {
    @GetMapping("/health")
    public String health() {
        return "{\"status\":\"ok\",\"runtime\":\"java\"}";
    }
}
