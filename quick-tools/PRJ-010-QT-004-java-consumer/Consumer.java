import java.util.HashSet;
import java.util.Set;

/** Consumidor idempotente em Java. Evento repetido nao gera segundo efeito. */
public class Consumer {
    private final Set<String> seen = new HashSet<>();
    private int effects = 0;

    public boolean consume(String eventId) {
        if (!seen.add(eventId)) {
            return false;
        }
        effects += 1;
        return true;
    }

    public int effects() {
        return effects;
    }

    public static void main(String[] args) {
        Consumer consumer = new Consumer();
        consumer.consume("evt-1");
        consumer.consume("evt-1");
        if (consumer.effects() != 1) {
            throw new IllegalStateException("efeito duplicado");
        }
        System.out.println("java_consumer_ok");
    }
}
