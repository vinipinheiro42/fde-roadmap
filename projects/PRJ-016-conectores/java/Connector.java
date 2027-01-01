import java.sql.*;
import java.util.ArrayDeque;

public class Connector {
    static final String URL = "jdbc:postgresql://127.0.0.1:5432/sharing";
    static final ArrayDeque<Connection> POOL = new ArrayDeque<>();
    static int failures = 0;
    static boolean open = false;

    static Connection borrow() throws SQLException {
        if (open) throw new SQLException("circuit open");
        Connection c = POOL.poll();
        if (c == null || c.isClosed()) c = DriverManager.getConnection(URL, "fde", "fde");
        return c;
    }

    static void release(Connection c) { POOL.add(c); }

    static void record(boolean ok) {
        if (ok) { failures = 0; return; }
        failures++;
        if (failures >= 3) open = true;
    }

    static String upsert(String key, String payload) throws SQLException {
        Connection c = borrow();
        try (PreparedStatement ps = c.prepareStatement(
                "insert into connector_events(idempotency_key, payload) values (?, ?) on conflict (idempotency_key) do nothing")) {
            ps.setString(1, key);
            ps.setString(2, payload);
            ps.executeUpdate();
            record(true);
            return key;
        } catch (SQLException ex) {
            record(false);
            throw ex;
        } finally {
            release(c);
        }
    }

    public static void main(String[] args) throws Exception {
        try (Connection c = DriverManager.getConnection(URL, "fde", "fde");
             Statement st = c.createStatement()) {
            st.execute("create table if not exists connector_events (idempotency_key text primary key, payload text not null)");
            st.execute("delete from connector_events");
        }
        upsert("evt-1", "contestacao");
        upsert("evt-1", "contestacao");
        upsert("evt-shared", "contestacao");
        try (Connection c = DriverManager.getConnection(URL, "fde", "fde");
             Statement st = c.createStatement();
             ResultSet rs = st.executeQuery("select count(*) from connector_events where idempotency_key = 'evt-1'")) {
            rs.next();
            if (rs.getInt(1) != 1) throw new IllegalStateException("duplicate row");
        }
        failures = 0;
        open = false;
        record(false);
        record(false);
        record(false);
        if (!open) throw new IllegalStateException("circuit should open");
        System.out.println("java_connector_ok");
    }
}
