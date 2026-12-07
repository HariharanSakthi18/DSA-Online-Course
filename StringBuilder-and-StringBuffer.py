public class Main {
    public static void main(String[] args) {

        StringBuffer sb = new StringBuffer("Python");

        sb.append(" Java");
        System.out.println(sb);

        sb.insert(6, " Programming");
        System.out.println(sb);

        sb.replace(0, 6, "Learn");
        System.out.println(sb);

        sb.delete(0, 6);
        System.out.println(sb);

        sb.reverse();
        System.out.println(sb);
    }
}
