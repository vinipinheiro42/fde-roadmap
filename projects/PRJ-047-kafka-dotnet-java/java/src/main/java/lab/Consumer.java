package lab;

import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Duration;
import java.util.ArrayList;
import java.util.List;
import java.util.Properties;
import org.apache.kafka.clients.consumer.ConsumerConfig;
import org.apache.kafka.clients.consumer.KafkaConsumer;
import org.apache.kafka.common.serialization.StringDeserializer;

public class Consumer {
    static void consume() {
        Properties props = new Properties();
        props.put(ConsumerConfig.BOOTSTRAP_SERVERS_CONFIG, "127.0.0.1:9092");
        props.put(ConsumerConfig.GROUP_ID_CONFIG, "java-contract");
        props.put(ConsumerConfig.AUTO_OFFSET_RESET_CONFIG, "earliest");
        props.put(ConsumerConfig.KEY_DESERIALIZER_CLASS_CONFIG, StringDeserializer.class.getName());
        props.put(ConsumerConfig.VALUE_DESERIALIZER_CLASS_CONFIG, StringDeserializer.class.getName());
        List<String> accepted = new ArrayList<>();
        try (KafkaConsumer<String, String> consumer = new KafkaConsumer<>(props)) {
            consumer.subscribe(List.of("dispute-contract"));
            long deadline = System.currentTimeMillis() + 8000;
            while (System.currentTimeMillis() < deadline) {
                var records = consumer.poll(Duration.ofMillis(400));
                records.forEach(record -> {
                    String value = record.value();
                    String id = extract(value, "event_id");
                    if (id != null && extractNumber(value, "amount") && !accepted.contains(id)) accepted.add(id);
                });
            }
        }
        try {
            StringBuilder json = new StringBuilder("[");
            for (int i = 0; i < accepted.size(); i++) {
                if (i > 0) json.append(",");
                json.append("\"").append(accepted.get(i)).append("\"");
            }
            json.append("]");
            Files.writeString(Path.of("/tmp/java-accepted.json"), json.toString());
        } catch (Exception ex) {
            throw new RuntimeException(ex);
        }
        System.out.println("java_consume_ok");
    }

    static String extract(String json, String key) {
        String needle = "\"" + key + "\":\"";
        int start = json.indexOf(needle);
        if (start < 0) return null;
        int from = start + needle.length();
        int end = json.indexOf("\"", from);
        return end < 0 ? null : json.substring(from, end);
    }

    static boolean extractNumber(String json, String key) {
        return json.contains("\"" + key + "\":");
    }
}
