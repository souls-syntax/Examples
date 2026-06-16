import java.awt.*;
import javax.swing.*;

// --- Header Panel ---
class HeaderPanel extends JPanel {
    public HeaderPanel() {
        setBackground(new Color(30, 30, 30));
        setPreferredSize(new Dimension(0, 80));
        setLayout(new BorderLayout());

        JLabel title = new JLabel("My Application", SwingConstants.CENTER);
        title.setFont(new Font("Arial", Font.BOLD, 28));
        title.setForeground(Color.WHITE);

        JLabel subtitle = new JLabel("Welcome back, Aakarsh", SwingConstants.CENTER);
        subtitle.setFont(new Font("Arial", Font.PLAIN, 14));
        subtitle.setForeground(new Color(180, 180, 180));

        JPanel textPanel = new JPanel(new GridLayout(2, 1));
        textPanel.setOpaque(false);
        textPanel.add(title);
        textPanel.add(subtitle);

        add(textPanel, BorderLayout.CENTER);
    }
}

// --- Nav Panel ---
class NavPanel extends JPanel {
    public NavPanel() {
        setBackground(new Color(45, 45, 45));
        setPreferredSize(new Dimension(160, 0));
        setLayout(new BoxLayout(this, BoxLayout.Y_AXIS));

        setBorder(BorderFactory.createEmptyBorder(20, 10, 20, 10));

        String[] navItems = {"Home", "Profile", "Settings", "About", "Logout"};

        for (String item : navItems) {
            JButton btn = new JButton(item);
            btn.setAlignmentX(Component.CENTER_ALIGNMENT);
            btn.setMaximumSize(new Dimension(140, 40));
            btn.setBackground(new Color(60, 60, 60));
            btn.setForeground(Color.WHITE);
            btn.setFocusPainted(false);
            btn.setBorderPainted(false);
            btn.setFont(new Font("Arial", Font.PLAIN, 14));
            btn.setCursor(Cursor.getPredefinedCursor(Cursor.HAND_CURSOR));

            btn.addMouseListener(new java.awt.event.MouseAdapter() {
                public void mouseEntered(java.awt.event.MouseEvent e) {
                    btn.setBackground(new Color(80, 80, 80));
                }
                public void mouseExited(java.awt.event.MouseEvent e) {
                    btn.setBackground(new Color(60, 60, 60));
                }
            });

            btn.addActionListener(e -> System.out.println("Navigating to: " + item));

            add(btn);
            add(Box.createRigidArea(new Dimension(0, 8)));  // spacing between buttons
        }
    }
}

// --- Card Component ---
class CardPanel extends JPanel {
    public CardPanel(String title, String description) {
        setBackground(new Color(55, 55, 55));
        setLayout(new BorderLayout(10, 10));
        setBorder(BorderFactory.createCompoundBorder(
            BorderFactory.createLineBorder(new Color(80, 80, 80)),
            BorderFactory.createEmptyBorder(15, 15, 15, 15)
        ));
        setPreferredSize(new Dimension(200, 120));

        JLabel titleLabel = new JLabel(title);
        titleLabel.setFont(new Font("Arial", Font.BOLD, 16));
        titleLabel.setForeground(Color.WHITE);

        JLabel descLabel = new JLabel("<html>" + description + "</html>");
        // wrap in html tags so text wraps inside the card
        descLabel.setFont(new Font("Arial", Font.PLAIN, 12));
        descLabel.setForeground(new Color(180, 180, 180));

        add(titleLabel, BorderLayout.NORTH);
        add(descLabel, BorderLayout.CENTER);
    }
}

// --- Content Panel ---
class ContentPanel extends JPanel {
    public ContentPanel() {
        setBackground(new Color(40, 40, 40));
        setLayout(new BorderLayout(10, 10));
        setBorder(BorderFactory.createEmptyBorder(20, 20, 20, 20));

        // section title
        JLabel sectionTitle = new JLabel("Dashboard");
        sectionTitle.setFont(new Font("Arial", Font.BOLD, 20));
        sectionTitle.setForeground(Color.WHITE);
        sectionTitle.setBorder(BorderFactory.createEmptyBorder(0, 0, 15, 0));

        // cards grid
        JPanel cardsPanel = new JPanel(new GridLayout(2, 3, 15, 15));
        cardsPanel.setOpaque(false);

        cardsPanel.add(new CardPanel("Projects", "3 active projects"));
        cardsPanel.add(new CardPanel("Tasks", "12 tasks pending"));
        cardsPanel.add(new CardPanel("Messages", "5 unread messages"));
        cardsPanel.add(new CardPanel("Reports", "Last updated today"));
        cardsPanel.add(new CardPanel("Team", "8 members online"));
        cardsPanel.add(new CardPanel("Settings", "Configure your app"));

        add(sectionTitle, BorderLayout.NORTH);
        add(cardsPanel, BorderLayout.CENTER);
    }
}

// --- Status Bar ---
class StatusBar extends JPanel {
    public StatusBar() {
        setBackground(new Color(25, 25, 25));
        setPreferredSize(new Dimension(0, 30));
        setLayout(new FlowLayout(FlowLayout.LEFT, 10, 5));

        JLabel status = new JLabel("Status: Ready");
        status.setForeground(new Color(150, 150, 150));
        status.setFont(new Font("Arial", Font.PLAIN, 12));
        add(status);
    }
}

// --- Main Frame ---
class HomeFrame extends JFrame {
    public HomeFrame() {
        setTitle("Homepage");
        setSize(900, 600);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);    // center on screen
        setLayout(new BorderLayout());

        add(new HeaderPanel(), BorderLayout.NORTH);
        add(new NavPanel(), BorderLayout.WEST);
        add(new ContentPanel(), BorderLayout.CENTER);
        add(new StatusBar(), BorderLayout.SOUTH);
    }
}

// --- Entry Point ---
public class Main {
    public static void main(String[] args) {
        // all swing operations must run on the Event Dispatch Thread
        EventQueue.invokeLater(() -> {
            try {
                UIManager.setLookAndFeel(UIManager.getSystemLookAndFeelClassName());
                // use system look and feel instead of default java one
            } catch (Exception e) {
                e.printStackTrace();
            }
            new HomeFrame().setVisible(true);
        });
    }
}
