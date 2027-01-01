import java.util.HashSet;
import java.util.Set;

public class Idempotency {
    static boolean applyOnce(Set<String> seen, String key) {
        return seen.add(key);
    }

    public static void main(String[] args) {
        Set<String> seen = new HashSet<>();
        if (!applyOnce(seen, "k1") || applyOnce(seen, "k1")) {
            throw new IllegalStateException("idempotency");
        }
        System.out.println("java_ok");
    }
}
