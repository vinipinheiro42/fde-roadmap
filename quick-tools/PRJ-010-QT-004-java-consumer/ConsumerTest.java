public class ConsumerTest {
    public static void main(String[] args) {
        Consumer consumer = new Consumer();
        if (!consumer.consume("a")) {
            throw new AssertionError("primeiro evento");
        }
        if (consumer.consume("a")) {
            throw new AssertionError("duplicata");
        }
        if (consumer.effects() != 1) {
            throw new AssertionError("efeitos");
        }
        System.out.println("java_test_ok");
    }
}
