public class Intent {
    static String intent(String text) {
        String lowered = text.toLowerCase();
        if (lowered.contains("contest")) return "contestacao";
        if (lowered.contains("saldo")) return "saldo";
        return "humano";
    }

    public static void main(String[] args) {
        if (!intent("quero contestar").equals("contestacao")) throw new IllegalStateException("contestacao");
        if (!intent("qual o saldo").equals("saldo")) throw new IllegalStateException("saldo");
        if (!intent("oi").equals("humano")) throw new IllegalStateException("humano");
        System.out.println("java_intent_ok");
    }
}
