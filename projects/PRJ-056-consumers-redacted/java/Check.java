import java.time.Duration;
import java.util.List;
import java.util.Properties;
import org.apache.kafka.clients.consumer.ConsumerConfig;
import org.apache.kafka.clients.consumer.KafkaConsumer;
import org.apache.kafka.common.serialization.StringDeserializer;

public class Check {
    public static void main(String[] args) {
        Properties props = new Properties();
        props.put(ConsumerConfig.BOOTSTRAP_SERVERS_CONFIG, "127.0.0.1:9092");
        props.put(ConsumerConfig.GROUP_ID_CONFIG, "java-redacted-" + System.currentTimeMillis());
        props.put(ConsumerConfig.AUTO_OFFSET_RESET_CONFIG, "earliest");
        props.put(ConsumerConfig.KEY_DESERIALIZER_CLASS_CONFIG, StringDeserializer.class.getName());
        props.put(ConsumerConfig.VALUE_DESERIALIZER_CLASS_CONFIG, StringDeserializer.class.getName());
        String seen = null;
        try (KafkaConsumer<String, String> consumer = new KafkaConsumer<>(props)) {
            consumer.subscribe(List.of("dispute-redacted"));
            long deadline = System.currentTimeMillis() + 8000;
            while (System.currentTimeMillis() < deadline && seen == null) {
                var records = consumer.poll(Duration.ofMillis(400));
                if (!records.isEmpty()) seen = records.iterator().next().value();
            }
        }
        if (seen == null || seen.contains("4111") || !seen.contains("[cartao]")) {
            System.err.println(seen);
            System.exit(1);
        }
        System.out.println("java_redacted_ok");
    }
}
